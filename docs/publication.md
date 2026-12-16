# Przygotowanie publikacji

To materiały dla opiekuna projektu. Widoczność, publikacja wydania i udostępnienie w zewnętrznym katalogu to osobne decyzje.

## Profil GitHub

- **Opis** — Osiem skilli dla Codex i Claude Code. Od analizy zmiany przez testy i przegląd kodu po gotowy PR.
- **Topics** — `ai-agents`, `agent-skills`, `claude-code`, `codex`, `code-review`, `developer-tools`, `software-engineering`
- **Podgląd** — [PNG 1280 × 640](../assets/social-preview.png) · [SVG](../assets/social-preview.svg)

## Przed publikacją

1. Przejrzyj historię, metadane, załączniki oraz ewentualne logi i dane klientów. Potwierdź dostępność repozytorium dla docelowych odbiorców. Nie zmieniaj widoczności bez zgody właściciela.
2. Porównaj [obie wersje](translation.md), uruchom [kontrole](../README.md#weryfikacja-repozytorium), przykład CSV i [próby instalacji](installation-checks.md). Osobno sprawdź wersję w `plugin.json` i `.claude-plugin/marketplace.json`.
3. Po autoryzowanym squash merge sprawdź SHA na `main` każdego repozytorium. Przypnij do niego próbę pobrania. Jeśli wyniki różnią się od tych z PR, przed wydaniem wyjaśnij różnicę.
4. Użyj poniższych notatek dla `v0.6.0` z opcją **Pre-release**. Wskaż zweryfikowany commit odpowiedniej wersji językowej. Przywracanie polega na powrocie do wcześniejszego źródła i SHA zgodnie z instrukcją instalacji.

## dev-flow v0.6.0 · wydanie pilotażowe

Osiem skilli dev-flow dla Codex i Claude Code pomaga ustalić wymagania, zaplanować pracę, zaimplementować zmianę i przygotować ją do przeglądu. Możesz też wybrać jeden skill, żeby zdiagnozować błąd lub sprawdzić gotowy PR.

### Wypróbuj eksport CSV

Jak zapisać kod `B,2`, żeby przecinek nie rozdzielił go na dwie kolumny? [Przykład](../examples/csv-export/) prowadzi od tego pytania do testów i opisu PR. Po sklonowaniu repozytorium uruchom w jego katalogu głównym dwa polecenia. Wystarczy Python 3.11 lub nowszy.

```sh
python examples/csv-export/export_codes.py
python -B -m unittest discover -s examples/csv-export -v
```

W wyniku zobaczysz `"B,2"` w jednym polu. Trzy testy powinny zakończyć się wynikiem `OK`.

### Zacznij pracę z agentem

[Szybki start](../README.md#szybki-start) pokazuje, jak zainstalować `dev-flow@df`. W nowej sesji w katalogu [przykładowego rejestru](../evals/fixtures/entries/) spróbuj takiego polecenia.

> Przeanalizuj dodanie eksportu CSV. Podaj kryteria odbioru dla przecinków i cudzysłowów. Na razie nie zmieniaj plików.

Aby wskazać skill wprost, poprzedź polecenie `$dev-flow:df-analyze-change` w Codex lub `/dev-flow:df-analyze-change` w Claude Code. Dla każdego języka użyj osobnego profilu.

### Przejście z 0.5.1

Marketplace zmienił nazwę z `aew` na `df`, a skille mają teraz prefiks `df-`. Zanim usuniesz `dev-flow@aew`, zapisz źródło i SHA. [Instrukcja migracji i powrotu](migration-0.6.0.md) opisuje zmianę instalacji i zapisanych wywołań.

### Sprawdzone wersje pluginu

- PL · `a73bd06b8a45290d9e8a36281fd78b503b765c56`
- EN · `80a1be76f8a7bf6990e6420b2689435b7b2d56e1`

[Wyniki instalacji](installation-checks.md) · [Historia zmian](../CHANGELOG.md) · [Zgłoś problem lub pomysł](../CONTRIBUTING.md)

## Propozycja wpisu na LinkedIn

> Czy agent może przejść wszystkie własne testy, a mimo to zmienić dane, których miał nie ruszać? W próbach dev-flow trzy z sześciu rozwiązań straciły precyzję liczby podczas migracji. Dopiero niezależne porównanie wartości ujawniło problem.
>
> Po doprecyzowaniu instrukcji wszystkie sześć kolejnych rozwiązań zachowało precyzję. To mała próba. Dlatego udostępniam również sposób jej wykonania i ograniczenia.
>
> W dev-flow zebrałem osiem skilli dla Codex i Claude Code. Zacznij od przykładu CSV. Jaki przypadek z własnej pracy dodałbyś do kolejnej próby?

Przed udostępnieniem dodaj adres repozytorium dostępnego odbiorcom oraz [raport z próby](pilot-2026-12-15.md).
