import mysql.connector
from mysql.connector import Error


class ConnectToDb:
    def __init__(self, host, database, user, password):
        try:
            self.connect = mysql.connector.connect(
                host=host,
                database=database,
                user=user,
                password=password)
            print("Laczenie")
        except Error as e:
            print("Wystapil blad polaczenia: ", e)

    def __del__(self):
        if self.connect.is_connected():
            self.connect.close()
            print("Zamknieto polaczenie z baza")

    def select_from_db(self, what):
        try:
            query = "Select * from ai where id = " + str(what)
            cursor = self.connect.cursor(buffered=True)
            cursor.execute(query)
            value = cursor.fetchall()
        except Error as e:
            print("Nie udalo sie pobrac danych:", format(e))
        finally:
            cursor.close()
            return value

    def update_db(self, what, which):
        try:
            query = "update ai set value = '" + str(what) + "' where id = " + str(which)
            cursor = self.connect.cursor(buffered=True)
            cursor.execute(query)
            self.connect.commit()
        except Error as e:
            print("Nie udalo sie zaaktualizowac danych:", format(e))
        finally:
            cursor.close()

    def wait_for_ready(self):
        ready = bool(self.select_from_db(3)[0][1])
        print("Oczekiwanie: ", ready)
        return ready
