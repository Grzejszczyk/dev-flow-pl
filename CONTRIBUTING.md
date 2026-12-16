# Współpraca przy dev-flow

Zacznij od jednego problemu. Jeśli agent zmienił pliki po prośbie o samą analizę, podaj zanonimizowane polecenie, oczekiwany zakres i rzeczywisty efekt. Przy błędzie instalacji dodaj wersję klienta, język pakietu, system i ostatnie udane polecenie.

- [Zgłoś błąd](https://github.com/Grzejszczyk/dev-flow-pl/issues/new?template=bug_report.md)
- [Zaproponuj zmianę](https://github.com/Grzejszczyk/dev-flow-pl/issues/new?template=feature_request.md)

Używaj danych syntetycznych. Pomiń tokeny, prywatne adresy, dane klientów i surowe logi. Do zgłoszenia wystarczy opis, bez gotowej poprawki.

## Przygotowanie PR

1. Przeczytaj [zasady projektu](AGENTS.md). Zmianę wspólnej procedury zacznij w wersji PL. Poprawkę językową zgłoś w odpowiedniej wersji. Zachowaj [zgodność wydań](docs/translation.md).
2. Pracuj na gałęzi z aktualnego `main`. Zachowaj samodzielność folderów skilli. Do zmiany walidatora dołącz test.
3. Wykonaj [kontrole lokalne](README.md#weryfikacja-repozytorium) i test przykładu. W repozytorium nie ma GitHub Actions.

```sh
python -B -m unittest discover -s examples/csv-export -v
git diff --check origin/main...HEAD
```

4. Opisz stan przed i po zmianie, sprawdzoną wersję i ograniczenia. Rozróżnij [przegląd statyczny, wykonanie zadania i dobór skilla](evals/README.md). Podaj przykład polecenia, którego skill nie powinien obsługiwać.
5. Po review właściciel decyduje o squash merge. [Przygotowanie wydania](docs/publication.md) to osobny etap.
