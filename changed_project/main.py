from ai import Dqn
from connection import ConnectToDb
from pathlib import Path

con = ConnectToDb(host="localhost", database="ai", user="root", password="WSO22@")
con.update_db(0, 1)
con.update_db(0, 2)
con.update_db(0, 3)
con.update_db(0, 5)
con.update_db(0, 6)
con.update_db(0, 7)
con.update_db(0, 8)
del con
if __name__ == '__main__':
    brain = Dqn(5, 3, 0.9)
    iteracje = 0
    path = Path('tensors.pt')
    if path.is_file():
        brain.load()
    while True:
        sensors = []
        con = ConnectToDb(host="localhost", database="ai", user="root", password="WSO22@")
        print("Czekam na swoja kolej")
        ready = con.wait_for_ready()
        if ready == 1:
            reward = con.select_from_db(2)[0][1]
            sensors.append(con.select_from_db(5)[0][1])
            sensors.append(con.select_from_db(6)[0][1])
            sensors.append(con.select_from_db(7)[0][1])
            sensors.append(con.select_from_db(8)[0][1] / 360)
            sensors.append(-sensors[-1])
            action = brain.update(reward, sensors)
            con.update_db(int(action), 1)
            con.update_db(0, 3)
            iteracje = iteracje + 1
            print("Ostatnia nagroda: ", reward)
            print("Punkty na serwerze: ", brain.score())
            print("Numer iteracji: ", iteracje)
        del con
