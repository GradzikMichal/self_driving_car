# Done by Paulina Merk with my help
import turtle
import mysql.connector
import numpy as np


def change_target(first_target):
    cur_pos_cel = first_target.pos()
    return first_target.goto((-cur_pos_cel[0]), (-cur_pos_cel[1]))


def move(moving_car, car_target, car_angle):
    temp_y = moving_car.ycor() + int(5 * np.cos(2 * np.pi * (car_angle / 360)))
    temp_x = moving_car.xcor() + int(5 * np.sin(2 * np.pi * (car_angle / 360)))
    print(temp_x, temp_y)
    if abs(temp_x) <= 270 and abs(temp_y) <= 270:
        moving_car.sety(temp_y)
        moving_car.setx(temp_x)
        pkt1 = -1
    else:
        pkt1 = -10
        return pkt1
    if moving_car.distance(car_target) < distance:
        pkt1 = 1
    return pkt1


def sensor(moving_car):
    cur_pos = moving_car.pos()
    table = []

    if (cur_pos[1] + 30) <= 270:
        wut = -1
    else:
        wut = -10
    table.append(wut)

    if (cur_pos[0] - 30) >= -270:
        wut = -1
    else:
        wut = -10
    table.append(wut)

    if (cur_pos[0] + 30) <= 270:
        wut = -1
    else:
        wut = -10
    table.append(wut)

    if (cur_pos[1] - 30) >= -270:
        wut = -1
    else:
        wut = -10
    table.append(wut)
    return table


def create_window():
    window = turtle.Screen()
    window.bgcolor("black")
    window.setup(width=1200, height=700)
    window.tracer(0)
    return window


def prepare_writing(prepare_pen, pos: []):
    prepare_pen.shape("square")
    prepare_pen.color("white")
    prepare_pen.penup()
    prepare_pen.hideturtle()
    prepare_pen.goto(pos[0], pos[1])
    return prepare_pen


def create_driving_place():
    t = turtle.Turtle()
    t.color("white")
    t.shape("square")
    t.penup()
    t.goto(-300, 300)
    t.pendown()
    t.forward(600)
    t.left(-90)
    t.forward(600)
    t.left(-90)
    t.forward(600)
    t.left(-90)
    t.forward(600)
    t.left(-90)


def create_car():
    new_car = turtle.Turtle()
    new_car.shape("circle")
    new_car.color("white")
    new_car.penup()
    new_car.goto(0, 0)
    new_car.direction = "Stop"
    return new_car


def create_target():
    new_target = turtle.Turtle()
    new_target.shape("circle")
    new_target.color("yellow")
    new_target.penup()
    new_target.goto(-240, 240)
    return new_target


if __name__ == "__main__":
    ruch = 0
    pkt = 0
    odczytZapis = []
    action = [0, 20, -20]
    angle = 0

    main_window = create_window()

    # pkt
    pen = turtle.Turtle()
    pen = prepare_writing(pen, [-220, 260])

    # ruch
    pen2 = turtle.Turtle()
    pen2 = prepare_writing(pen2, [20, 260])

    create_driving_place()
    car = create_car()
    target = create_target()
    distance = car.distance(target)

    while True:
        mydb = mysql.connector.connect(
            host="10.100.216.93",
            user="admin",
            password="PWSO22@",
            database="ai"
        )

        main_window.update()

        cursor = mydb.cursor()
        cursor.execute("SELECT value FROM ai WHERE id=3")
        result = cursor.fetchall()
        db_state = result[0][0]
        cursor.close()
        print("poczatek", db_state)

        pen.clear()
        pen.write(car.pos(), align="center", font=("Courier", 18, "normal"))

        if db_state == 0:

            cursor = mydb.cursor()
            cursor.execute("SELECT value FROM ai WHERE id=1")
            result = cursor.fetchall()
            walk_list = result[0][0]
            cursor.close()

            car.direction = walk_list
            pkt -= 1
            rotation = action[car.direction]
            angle = angle + rotation
            movement = move(car, target, angle)
            distance = car.distance(target)
            sensors = sensor(car)
            car.color("white")

            if car.distance(target) < 20:
                car.color("green")
                pkt = pkt + 10
                movement = 10
                change_target(target)

            points_list = [pkt]
            movement_list = [ruch]

            cursor = mydb.cursor()
            sql = "UPDATE ai SET value=%s WHERE id=2 "
            cursor.execute(sql, movement_list)
            mydb.commit()
            cursor.close()
            cursor = mydb.cursor()

            tablica_list = []

            cursor = mydb.cursor()
            sql = "UPDATE ai SET value='" + str(sensors[0]) + "' WHERE id=6 "
            cursor.execute(sql)
            mydb.commit()
            cursor.close()
            cursor = mydb.cursor()

            cursor = mydb.cursor()
            sql = "UPDATE ai SET value='" + str(sensors[1]) + "' WHERE id=5 "
            cursor.execute(sql)
            mydb.commit()
            cursor.close()
            cursor = mydb.cursor()

            cursor = mydb.cursor()
            sql = "UPDATE ai SET value='" + str(sensors[2]) + "' WHERE id=7 "
            cursor.execute(sql)
            mydb.commit()
            cursor.close()
            cursor = mydb.cursor()

            cursor = mydb.cursor()
            sql = "UPDATE ai SET value='" + str(angle) + "' WHERE id=8 "
            cursor.execute(sql)
            mydb.commit()
            cursor.close()
            cursor = mydb.cursor()

            db_state = 1
            sql = "UPDATE ai SET value=1 WHERE id=3 "

            cursor.execute(sql)
            mydb.commit()
            cursor.close()
        else:
            main_window.update()
            pen.clear()
            pen.write(car.pos(), align="center", font=("Courier", 18, "normal"))
            pen2.clear()
            pen2.write(ruch, align="center", font=("Courier", 18, "normal"))
            print("Czekam")
        mydb.close()
