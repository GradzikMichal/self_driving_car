import random
import torch
import torch.nn as nn
import torch.nn.functional as f
import torch.optim as optim
from torch.autograd import Variable


class Network(nn.Module):

    def __init__(self, input_size, action):
        super(Network, self).__init__()
        self.input_size = input_size
        self.action = action
        self.l1 = nn.Linear(input_size, 10)
        self.l2 = nn.Linear(10, 30)
        self.l3 = nn.Linear(30, 30)
        self.l4 = nn.Linear(30, action)

    def forward(self, state):
        first_layer = f.relu(self.l1(state))
        second_layer = f.relu(self.l2(first_layer))
        third_layer = f.relu(self.l3(second_layer))
        fourth_layer = self.l4(third_layer)
        return fourth_layer


class ReplayMemory(object):

    def __init__(self, capacity):
        self.capacity = capacity
        self.memory = []

    def push(self, event):
        self.memory.append(event)
        if len(self.memory) > self.capacity:
            del (self.memory[0])

    def sample(self, batch_size):
        samples = zip(*random.sample(self.memory, batch_size))
        return map(lambda x: Variable(torch.cat(x, 0)), samples)


class Dqn():

    def __init__(self, input_size, nb_action, gamma):
        self.gamma = gamma
        self.reward_window = []
        self.model = Network(input_size, nb_action)
        self.memory = ReplayMemory(1000000)
        self.optimizer = optim.Adam(self.model.parameters(), lr=0.001)
        self.last_state = torch.Tensor(input_size).unsqueeze(0)
        self.last_action = 0
        self.last_reward = 0
        self.iter = 0

    def select_action(self, state):
        probs = f.softmax(self.model(Variable(state, volatile=True)) * 200)  #temp param = 7
        action = probs.multinomial(num_samples=1)
        return action.data[0, 0]

    def learn(self, batch_state, batch_next_state, batch_reward, batch_action):
        outputs = self.model(batch_state).gather(1, batch_action.unsqueeze(1)).squeeze(1)
        next_output = self.model(batch_next_state).detach().max(1)[0]  #zero bo state jest na 0 indeksie
        target = self.gamma * next_output + batch_reward
        td_loss = f.smooth_l1_loss(outputs, target)
        self.optimizer.zero_grad()
        td_loss.backward(retain_graph=True)
        self.optimizer.step()
        self.iter += 1
        print(self.iter)

    def update(self, reward, new_signal):
        new_state = torch.Tensor(new_signal).float().unsqueeze(0)
        self.memory.push(
            (self.last_state, new_state, torch.LongTensor([int(self.last_action)]), torch.Tensor([self.last_reward])))
        action = self.select_action(new_state)
        if len(self.memory.memory) > 100:
            batch_state, batch_next_state, batch_action, batch_reward = self.memory.sample(100)
            self.learn(batch_state, batch_next_state, batch_reward, batch_action)
        self.last_action = action
        self.last_state = new_state
        self.last_reward = reward
        self.reward_window.append(reward)
        if len(self.reward_window) > 10000:
            del (self.reward_window[0])
        print("Ruch= " + str(action.numpy()))
        return action

    def save(self):
        torch.save({'state_dict': self.model.state_dict(),
                    'optimizer': self.optimizer.state_dict(),
                    }, 'last_brain.pth')

    def score(self):
        return sum(self.reward_window) / (len(self.reward_window) + 1.)
