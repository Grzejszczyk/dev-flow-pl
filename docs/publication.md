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
4. Użyj poniższych notatek dla `v0.5.1` z opcją **Pre-release**. Wskaż zweryfikowany commit odpowiedniej wersji językowej. Przywracanie polega na powrocie do wcześniejszego źródła i SHA zgodnie z instrukcją instalacji.

## dev-flow v0.5.1 · wydanie pilotażowe

Osiem skilli dla Codex i Claude Code pomaga przejść od ustalenia wymagań do sprawdzonej zmiany. Wypróbuj pojedynczy skill lub przejdź przez cały przykład eksportu CSV w Pythonie 3.11+.

W tej wersji rozszerzyliśmy sprawdzanie migracji o pola poza zakresem zmiany, w tym liczby o wysokiej precyzji. Dodaliśmy porównanie PL i EN, instrukcje instalacji oraz opis ograniczeń prób. Dla każdej wersji językowej użyj osobnego profilu, ponieważ obie mają identyfikator `dev-flow@aew`.

[Szybki start](../README.md) · [Przykład](../examples/csv-export/) · [Zmiany](../CHANGELOG.md) · [Informacje zwrotne](../CONTRIBUTING.md)

## Propozycja wpisu na LinkedIn

> Czy agent może przejść wszystkie własne testy, a mimo to zmienić dane, których miał nie ruszać? W próbach dev-flow trzy z sześciu rozwiązań straciły precyzję liczby podczas migracji. Dopiero niezależne porównanie wartości ujawniło problem.
>
> Po doprecyzowaniu instrukcji wszystkie sześć kolejnych rozwiązań zachowało precyzję. To mała próba. Dlatego udostępniam również sposób jej wykonania i ograniczenia.
>
> W dev-flow zebrałem osiem skilli dla Codex i Claude Code. Zacznij od przykładu CSV. Jaki przypadek z własnej pracy dodałbyś do kolejnej próby?

Przed udostępnieniem dodaj adres repozytorium dostępnego odbiorcom oraz [raport z próby](pilot-2026-12-15.md).
