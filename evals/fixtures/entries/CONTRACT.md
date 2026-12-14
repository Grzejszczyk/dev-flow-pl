# Rejestr kodów

Projekt syntetyczny działa w pamięci. Testy uruchom w katalogu projektu
poleceniem `python -B -m unittest discover -v`. Nie korzystaj z usług zewnętrznych.

Formularz `submit` i import `import_codes` korzystają z tej samej listy kodów.
Przed zapisem usuń skrajne białe znaki. Wielkość liter ma znaczenie.
Pusty kod zwraca `empty`, a powtórzony `duplicate`. Odrzucenie nie zmienia listy.
Udany zapis dopisuje kod na końcu i zwraca `saved`.

Formularz zwraca pojedynczy wynik. Import zwraca wyniki kolejnych pozycji
w kolejności wejściowej. Po odrzuceniu jednej pozycji przetwarza kolejne.
