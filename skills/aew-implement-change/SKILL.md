---
name: aew-implement-change
description: "Zaimplementuj funkcję, popraw błąd, zrefaktoryzuj kod lub zmień dokumentację w uzgodnionym zakresie. Dobierz testy i wykonaj self-review."
---

# Implementacja uzgodnionej zmiany

Doprowadź autoryzowany zakres do sprawdzalnego rezultatu.

## Przed edycją

1. Odczytaj lokalne instrukcje, kryteria akceptacji i zakres zgody. Sprawdź
   branch i stan plików. Zachowaj niepowiązane zmiany.
2. Przygotuj branch zgodny z regułami projektu. Dla nowej pracy użyj aktualnej
   bazy. Kontynuując istniejący PR, sprawdź jego branch zamiast zakładać nowy.
3. Przy zmianie kodu znajdź podobną funkcję i jej testy, jeśli istnieją.
   Prześledź istotne wywołania od wejścia do wyniku lub zapisu. Ustal, gdzie
   projekt definiuje daną regułę, kto z niej korzysta i co ma pozostać bez zmian.
   Zajrzyj do profilu projektu, jeśli opisuje granice modułów lub wzorce.
   Przy większej zmianie sprawdź wcześnie ryzykowne założenie. Gdy użycie API
   budzi wątpliwości, ustal wersję zależności w projekcie i sprawdź właściwą
   oficjalną dokumentację. Zaznacz brak potwierdzenia. Proste operacje niezależne
   od wersji nie wymagają wyszukiwania.
4. Dobierz przygotowanie do wpływu zmiany. Przy drobnej edycji bez wpływu
   na zachowanie wystarczy ustalić oczekiwany efekt i właściwą kontrolę.
   Przed edycją C# przeczytaj [zasady formatowania](references/csharp-formatting.md).
   Stosuj je tam, gdzie projekt nie określa własnej reguły.
   - **Funkcja.** Ustal, po czym użytkownik rozpozna sukces i co ma się stać
     w istotnym przypadku błędu. Uwzględnij stan danych po obu operacjach.
   - **Poprawka.** Jeśli próba może powtórzyć zapis, najpierw sprawdź skutki
     poprzedniej operacji. W razie potrzeby użyj izolacji, zachowując cudze
     zmiany. Przed zmianą kodu produktu potwierdź niepowodzenie scenariusza
     regresji na wersji z błędem. Odróżnij błąd produktu od awarii narzędzia
     lub usługi. Gdy reprodukcja jest niedostępna, opisz dowody, hipotezę
     i ograniczenie.
   - **Refaktoryzacja.** Przed zmianą sprawdź wyniki, błędy i skutki uboczne
     istotne dla wywołujących. Uzupełnij testy tam, gdzie brakuje ochrony.
     Oddziel zlecone zmiany zachowania od porządkowania kodu. Znalezioną przy
     okazji usterkę poza zakresem zgłoś bez naprawiania.

## Realizacja

5. Wykonaj najmniejszą spójną zmianę kodu, testów i dokumentacji. Większą pracę
   podziel na działające fragmenty, sprawdzając je po kolei. Nie narzucaj
   limitu linii ani commitu po każdym kroku.
   - Wybierz proste rozwiązanie zgodne z granicami modułów. Wykorzystaj
     pasujący kod projektu. Unikaj powielania reguł i równoległych mechanizmów.
     Nową warstwę lub abstrakcję wprowadź dla konkretnej potrzeby.
   - Przed dodaniem biblioteki sprawdź, czy wystarczy istniejący mechanizm lub
     biblioteka standardowa. Oceń zgodność wersji, utrzymanie i konfigurację.
     Użyj narzędzi projektu i sprawdź zmiany w zależnościach oraz pliku blokady.
     Uzgodnij istotne koszty i zobowiązania wykraczające poza ustalenia.
   - Używaj jednoznacznych nazw i czytelnego zapisu zgodnego z projektem.
   - Utrzymuj jedno źródło każdej decyzji. ADR dodaj dla istotnego trwałego wyboru.
     Nowy istotny konflikt wymagań lub rozszerzenie zakresu przekaż właścicielowi.
     Kontynuuj niezależną pracę bez ponawiania pytań o udzielone zgody.

## Weryfikacja i zakończenie

6. Uruchom właściwe kontrole projektu. Po poprawce potwierdź powodzenie
   tego samego scenariusza regresji, jeśli można go wykonać.
   Po refaktoryzacji porównaj wyniki tych samych przypadków z wersją wyjściową.
   Dla funkcji potwierdź oczekiwany wynik i obsługę błędu. Jeśli testy nie
   obejmują całej ścieżki, sprawdź zachowanie przez dotknięte punkty wejścia.
   Przykładowo, gdy formularz i import korzystają ze wspólnej reguły, sprawdź
   oba sposoby zapisu i skutki odrzucenia danych. Odróżniaj build, testy,
   bazę/migracje i odbiór UI. Potwierdź aktualność uruchomionej wersji
   i trwałość zapisu, gdy dotyczą kryteriów.
   Przy migracji sprawdź na odizolowanej kopii, czy zmieniły się tylko
   wskazane dane. Porównaj również pola i rekordy poza zakresem zmiany,
   w tym wartości wrażliwe na konwersję, np. liczby o dużej precyzji.
   Sprawdź stan po błędzie i skutki ponowienia, gdy dotyczy to zadania.
   Przy odbiorze UI sprawdź aktualność wersji. Po istotnej zmianie obejrzyj
   działający ekran i porównaj go ze wzorcami projektu. Dobierz do ryzyka
   rozmiary ekranu, motywy, obsługę klawiaturą, długie treści, brak danych,
   ładowanie i błędy. Przy zapisie uwzględnij walidację i wynik po odświeżeniu.
   Ponowne wysłanie sprawdzaj tylko w izolacji na danych syntetycznych po
   ustaleniu skutków poprzedniej próby. Zgłoś brak możliwości odbioru UI.
7. Wykonaj self-review diffu względem bazy. Sprawdź kompletność, regresje,
   czytelność, formatowanie, dokumentację, przypadkowe pliki i sekrety.
   Przy refaktoryzacji oceń, co ułatwia utrzymanie kodu. Usuń własne zbędne
   zmiany i pozostałości prób. Oceń usunięte asercje, pominięte testy,
   wyłączone reguły i obniżone progi. Nie osłabiaj kontroli wyłącznie dla
   zielonego wyniku. Uzasadnioną zmianę kontroli opisz wraz z dowodem
   zachowania wymaganego kontraktu. Po poprawkach sprawdź dotknięty zakres.
8. Przy rzeczywistym przerwaniu lub przekazaniu pracy zapisz w istniejącym
   zadaniu lub krótkiej notatce zakres, źródła decyzji i zgód, branch/PR,
   stan zmian, dowody kontroli z wersją oraz następny krok i otwarte sprawy.
   Przy wznowieniu sprawdź aktualność tych danych. Nie unieważniaj wcześniejszej
   zgody ani nie uznawaj starych wyników za dowód dla nowego kodu.
9. Commit, push i PR wykonaj, jeśli obejmuje je zadanie lub stała reguła
   projektu. Merge i publikację traktuj jako osobne zakresy zgody.

## Wynik

Działająca zmiana albo precyzyjnie opisany brak, dowody kontroli, wynik
self-review i ograniczenia. Wskazuj pominięte testy oraz ich skutek.
Nie deklaruj „wdrożono” na podstawie samego PR lub zielonego CI.
Jawne polecenie użytkownika ma pierwszeństwo przed wskazówkami skilla
w granicach zasad środowiska.
