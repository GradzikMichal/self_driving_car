# Self driving car

Projekt wykonany z kursu wykupionego na udemy. Był to jeden z pierwszy, większych projektów ze sztucznej inteligencji.
Kod został dostarczony przez twórcę kursu oraz wyjaśniona. Oczywiście bawiłem się kodem na wiele sposobów zmieniając parametry modelu takie jak pamięć auta albo wartości kar za wjechanie w ścianę albo piasek.

W tym projekcie auto ma wyznaczone dwa punktu które go nagradzają, reszta przestrzeni go karze. Auto jest wyposażone w 3 "czujniki" za pomocą których auto analizuje najlepszy możliwy krok, który i tak zostaje wybrany na podstawie prawdopodobieństwa.

Projekt ten został też przeze mnie wstępnie zmodyfikowany by działa na dwóch Raspberry Pi oraz z bazą danych. Razem z Pauliną Merk napisaliśmy kod umieszczony w "\changed_project"
Na jednym Raspberry znajdował się przerobiony plik ai.py oraz baza danych a na drugim plik map.py oraz GUI. 
Przerobienie plików nie było problematyczne, największym problemem okazała się komunikacja z bazą danych. Problem pojawiał się z zapisem i odczytem do bazy danych.
Rozwiązaniem okazała się "flaga" ustawiona w rekordzie bazy, która informowała jaka maszyna ma odczytać informacje z bazy danych.

Tak wygląda GUI:<br>
<img src="img/car.png">

Z biegiem czaasu stwierdzam że ten kod można by było napisać lepiej i muszę go przepisać i poprawić