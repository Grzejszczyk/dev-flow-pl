# Utrzymanie wersji językowych

Wspólny standard rozwijamy w [wersji polskiej](https://github.com/Grzejszczyk/dev-flow-pl). Obie wersje mają tę samą funkcjonalność, układ plików i numer pakietu. Każde repozytorium działa samodzielnie i ma własną historię Git.

W wersji `0.6.0` oba repozytoria używają marketplace `df` oraz nazw `df-*`. Punkty wyjścia do [migracji](migration-0.6.0.md) to commity `0.5.1` z `main` po scaleniu zmian przygotowujących publikację.

- PL · `e6503b75b735a22c5ef9a77ad0d2ec8dfa6ad152`
- EN · `b8caaf3e6e016e9c917a9b51ddc27fd81ce62ac2`

[Raport z instalacji](installation-checks.md) podaje sprawdzone commity `0.6.0` z obu gałęzi `main` oraz osobno rewizje użyte do prób migracji przed scaleniem.

## Punkt odniesienia dla prób 0.5.1

| Element | Wartość |
| --- | --- |
| Wersja źródłowa | `0.5.1` |
| Źródło skilli PL | [430c7ba343b9cece21e4dc1b985615f1173cb2a4](https://github.com/Grzejszczyk/dev-flow-pl/commit/430c7ba343b9cece21e4dc1b985615f1173cb2a4) |
| Odpowiadająca wersja skilli EN | `f9d8536cf9fab0670c6bbab3fcf79b3293a37d67` |

Te rewizje identyfikują parę wyjściową przed przygotowaniem publikacji. Późniejsze poprawki opisu i dystrybucji odnotowujemy w [historii zmian](../CHANGELOG.md). Do instalacji i profilu projektu zawsze wybieraj SHA z repozytorium danego języka.

## Następna aktualizacja

1. Wybierz sprawdzony commit PL i potwierdź wersję w `plugin.json`. W polskim repozytorium porównaj go z ostatnią zsynchronizowaną rewizją przez `git diff --name-status --find-renames OLD_SHA NEW_SHA`. Sprawdź również usunięcia i zmiany nazw.
2. Przenieś tylko różnice. Zachowaj identyczne ścieżki, nazwy skilli, kontrakty, przypadki, testy i licencję. Dostosuj język, kotwice i adres instalacji. W raportach zachowaj odniesienia do faktycznie badanych wersji. Nie kopiuj katalogów lokalnych.
3. Zaktualizuj oba katalogi i numery wersji razem. Uruchom [kontrole](../README.md#weryfikacja-repozytorium) w każdym repozytorium. Mając oba katalogi obok siebie, uruchom poniższe polecenie z dowolnej wersji.

```sh
python scripts/check_mirror.py ../dev-flow-pl ../dev-flow-en
```

4. Porównaj znaczenie zgód, wyjątków, danych przykładowych i kryteriów weryfikacji. Kontrola struktury nie ocenia jakości tłumaczenia. Gdy zmienia się zachowanie, przeprowadź [odpowiednie próby](../evals/README.md) w świeżych sesjach i odnotuj braki.
5. W PR-ach wskaż wersję źródłową, odpowiadające sobie zmiany oraz wyniki kontroli. Po scaleniu zapisz parę docelowych SHA w notatkach wydania. Synchronizacja jest wykonywana na żądanie. Nie zmieniaj przy tym widoczności ani instalacji użytkowników.
