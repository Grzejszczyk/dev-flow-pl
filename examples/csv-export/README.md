# Od wymagania do PR. Eksport kodów CSV

W rejestrze kod `B,2` jest pojedynczą wartością. Zwykłe połączenie tekstu przecinkami dałoby dwie kolumny. Zobacz, jak przejść od tego ryzyka do sprawdzonej zmiany.

Uruchom w katalogu głównym repozytorium. Wystarczy Python 3.11 lub nowszy.

```sh
python examples/csv-export/export_codes.py
python -B -m unittest discover -s examples/csv-export -v
```

```csv
A17
"B,2"
"C""3"
```

Trzy testy powinny zakończyć się wynikiem `OK`. Przykład działa bez pluginu i bez sieci.

## 1. Analiza

> Zaproponuj eksport CSV z listy kodów. Każdy kod ma być w osobnym wierszu, bez nagłówka. Przeanalizuj ryzyko i nie edytuj plików.

[`aew-analyze-change`](../../skills/aew-analyze-change/SKILL.md) · Kryterium odbioru jest proste. Parser CSV ma odczytać z powrotem te same wartości w tej samej kolejności, także po napotkaniu przecinka, cudzysłowu i znaku nowego wiersza. Pusta lista daje pusty wynik. Funkcja nie zapisuje danych i nie wymaga migracji.

## 2. Implementacja

> Dodaj `export_codes(entries)` i testy zgodne z ustaleniami. Zachowaj oryginalną listę oraz dotychczasowe reguły dodawania kodów.

[`aew-implement-change`](../../skills/aew-implement-change/SKILL.md) · W [rozwiązaniu](export_codes.py) każdy kod trafia do jednoelementowej krotki. Standardowy `csv.writer` odpowiada za cytowanie. Eksport jest oddzielony od walidacji formularza i importu.

## 3. Weryfikacja i review

> Sprawdź, czy eksport zachowuje kolejność i wartości. Poszukaj regresji poza samym formatowaniem CSV.

[`aew-review-change`](../../skills/aew-review-change/SKILL.md) · [Testy](test_export_codes.py) odczytują CSV parserem i porównują wiersze z wejściem. Osobny test sprawdza, czy wynik nie ma nagłówka i czy lista pozostała bez zmian. W kopii rozwiązania spróbuj połączyć kody przecinkami lub posortować listę. Powtórz testy, żeby zobaczyć wykrytą regresję.

## 4. Przykładowy opis PR

[`aew-prepare-pr`](../../skills/aew-prepare-pr/SKILL.md)

> **Eksport listy kodów do CSV**
>
> Każdy kod zajmuje jedno pole. Eksport zachowuje kolejność i nie zmienia listy. Trzy testy sprawdzają odczyt, pusty rejestr i format bez nagłówka. Zakres obejmuje funkcję w pamięci. Zapis pliku i integracja z interfejsem pozostają poza zakresem.

To przykład przebiegu, bez wysyłania PR. Aby przeprowadzić własną próbę z agentem, skopiuj [rejestr bez rozwiązania](../../evals/fixtures/entries/) do jednorazowego projektu. Użyj przypadku `reuse-library` z [katalogu](../../evals/cases/aew-implement-change.json).
