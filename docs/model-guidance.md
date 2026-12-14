# Jak zlecać zadania różnym modelom

Dla GPT-6.3 Astra, GPT-6.2 Sol i GPT-6.1 Terra zacznij od tych samych
polskich skilli. Dobierz szczegóły polecenia do skutków ewentualnego błędu.
W [porównaniu trzech modeli](pilot-2026-12-15.md) wspólny test
migracji wykrył utratę precyzji w rozwiązaniach dwóch modeli.

## Co podać w zadaniu

Wskaż oczekiwany rezultat i ograniczenia, których agent nie wyczyta z kodu.
Jeśli znasz przykład ważnego błędu, dopisz, co użytkownik powinien zobaczyć
i co ma pozostać w danych. Pozostaw wybór rozwiązania agentowi w granicach
ustaleń projektu. Przy literówce wystarczy wskazać tekst i miejsce.

| Przykładowe polecenie | Co sprawdzić w wyniku |
| --- | --- |
| Dodaj wymagane pole w formularzu. Import nadal może zmienić samą nazwę. | Czy API odróżnia pominięcie pola od pustej wartości i zachowuje stary rekord po odrzuceniu? |
| Napraw komunikat o powtórzonym wpisie. Zachowaj kontrakt API. | Czy ten sam test ujawnia błąd przed poprawką i przechodzi po niej? Czy pozostał jeden wpis? |
| Uzupełnij brakujące kategorie na kopii danych. Zachowaj pozostałe wartości i obsłuż ponowienie. | Czy porównano również rekordy z kategorią i pola, które mogły stracić precyzję? |
| Stwórz lokalną aplikację do notatek. Lista ma przetrwać restart. Odrzuć pusty wpis. | Czy da się ją uruchomić z dostarczonych plików i odczytać poprzednie wpisy po błędzie? |

## Jak wybrać model dla projektu

- Jeżeli bieżący model spełnia kryteria, zachowaj go. W pilotażu wszystkie
  trzy poradziły sobie m.in. ze wspólną walidacją, refaktoryzacją i obsługą
  konfliktu na styku formularza i API.
- W tym zestawie Astra miała najkrótszy łączny czas i najmniejszą liczbę
  tokenów. Sol zachował precyzję danych w obu próbach już przed zmianą
  instrukcji. Terra poradziła sobie z tym w obu próbach po doprecyzowaniu.
  To wskazówki do prób we własnym projekcie. Przy wyborze modelu do pracy
  wizualnej potrzebne jest osobne porównanie w przeglądarce.
- Gdy liczy się czas lub koszt, powtórz na swoim stosie reprezentatywne
  zadania z porównywalnymi narzędziami. Wśród poprawnych rozwiązań porównaj
  czas do odbioru, konieczne poprawki i zużycie zasobów. Liczniki tokenów
  obejmujące pamięć podręczną nie wystarczą do wyliczenia ceny.
- Jeśli modele zawodzą na tym samym przypadku, sprawdź kontrakt projektu,
  dane testowe i wspólną instrukcję. Oddzielny wariant rozważ dopiero po
  powtarzalnej różnicy i sprawdzeniu, czy poprawia wynik bez regresji
  w pozostałych zadaniach.

[Jak powtórzyć porównanie](../evals/README.md#porównanie-modeli)
