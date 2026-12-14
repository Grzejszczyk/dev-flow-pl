---
name: aew-create-application
description: "Zbuduj i uruchom nową aplikację od podstaw lub z istniejącego szkieletu, także w większym repozytorium. Użyj przy zleceniu stworzenia aplikacji. Pomiń przy samej analizie, konfiguracji dev-flow lub dodawaniu funkcji do istniejącej aplikacji."
---

# Tworzenie aplikacji

Punktem wyjścia jest opis potrzeby, odbiorcy i ograniczeń z rozmowy oraz
dostępnych materiałów. Dostarcz uzgodniony zakres i sposób lokalnego uruchomienia.

## Cel i miejsce pracy

1. Ustal, kto ma wykonać jaką czynność i po czym rozpozna sukces. Określ
   zakres pierwszej użytecznej wersji, istotny błąd oraz pozostałe wymagania.
   Uszanuj zlecenie ograniczone do prototypu lub szkieletu. Przy samej
   analizie lub planowaniu zakończ odpowiedzią w uzgodnionej formie bez budowy.
2. Sprawdź katalog docelowy, lokalne instrukcje, profil i istniejące pliki.
   W repozytorium sprawdź stan Git i zastosuj zasady projektu dotyczące gałęzi.
   Przed użyciem generatora sprawdź, co nadpisze. Zachowaj pracę użytkownika.
   Brak repozytorium lub profilu sam w sobie nie blokuje budowy lokalnej.
3. Korzystaj z podjętych decyzji. Rozstrzygaj odwracalne szczegóły techniczne
   w ramach zlecenia. Gdy wybór istotnie zmienia produkt, koszt lub sposób
   przechowywania danych, najpierw sprawdź dostępne źródła. Zapytaj tylko
   o brakującą decyzję właściciela.
   Kontynuuj niezależną pracę.

## Od pierwszej funkcji do pełnego zakresu

4. Dopasuj technologie do wymagań, środowiska i utrzymania. Określ podział
   odpowiedzialności, model danych oraz potrzebę przechowywania danych
   między uruchomieniami. Uzasadnij istotne wybory. Zacznij od najprostszego
   układu, który pozwala sprawdzić ryzykowne założenie.
5. Przed dodaniem zależności porównaj ją z dostępnymi narzędziami i biblioteką
   standardową. Sprawdź zgodność wersji, koszt utrzymania i zmiany konfiguracji.
   Niepewne użycie API zweryfikuj w oficjalnym źródle dla wybranej wersji.
   Zachowaj konwencje projektu dotyczące pakietów i plików blokady wersji.
   Przed edycją C# przeczytaj [zasady formatowania](references/csharp-formatting.md)
   i stosuj je tam, gdzie projekt nie określa własnych.
6. Przygotuj lokalne uruchomienie. Zrealizuj wcześnie jedną użyteczną czynność
   od wejścia użytkownika po wynik. Przykładowo w rejestrze dodaj wpis
   i odczytaj go ponownie. Sprawdź ją, a następnie dokończ wszystkie pozostałe
   zlecone funkcje. Zadbaj o powtarzalny start, testy i krótką instrukcję
   uruchomienia bez sekretów. Oznacz atrapy i ograniczenia prototypu.

## Odbiór i wynik

7. Uruchom aplikację według instrukcji. Sprawdź sukces i błąd przez rzeczywisty
   punkt wejścia, np. polecenie CLI, żądanie API lub formularz. Do prób zapisu
   użyj izolowanego środowiska i danych syntetycznych. Przed ponowieniem
   sprawdź skutki poprzedniej próby. Gdy wymagana jest trwałość, odczytaj
   dane po ponownym uruchomieniu. Sprawdź stan po błędzie.
8. Dla interfejsu graficznego zastosuj dostępne wzorce lub materiały użytkownika.
   Zadbaj o widoczną główną czynność, etykiety, kolejność fokusu i sposób
   poprawienia błędu. Potwierdź wersję aplikacji i obejrzyj ją w docelowych
   rozmiarach. Dobierz do funkcji próby klawiaturą, pusty widok, ładowanie,
   długie treści, walidację, błąd i ponowne wysłanie. Gdy nie możesz obejrzeć
   UI, wskaż brak odbioru.
9. Przejrzyj całość zmian, również nowe pliki i wynik generatora. Usuń własne
   pozostałości prób. Podaj efekt, komendy startu i testów, wyniki, ograniczenia
   i pozostałe decyzje. Nie przypisuj powodzenia niewykonanym kontrolom.

Commit, push i PR wykonaj zgodnie z poleceniem lub regułami projektu.
Budowa aplikacji sama nie upoważnia do adopcji dev-flow, zmian ustawień usług,
merge ani publikacji. Jawne polecenie ma pierwszeństwo przed wskazówkami
skilla w granicach zasad środowiska.
