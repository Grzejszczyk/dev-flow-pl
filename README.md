# <img src="assets/mark.svg" width="38" height="38" alt=""> dev-flow

**[🇵🇱 Polski](https://github.com/Grzejszczyk/dev-flow-pl#readme)** · [🇬🇧 English](https://github.com/Grzejszczyk/dev-flow-en#readme)

**Od pomysłu do sprawdzonego PR.** Osiem skilli dla Codex i Claude Code pomaga ustalić zakres zmiany, napisać kod i sprawdzić wynik przed scaleniem.

[Pilotaż · 0.6.0](CHANGELOG.md) · [Przykład CSV](examples/csv-export/) · [Wyniki prób](docs/pilot.md#wykonane-próby) · [MIT](LICENSE)

## Po co dev-flow?

Zlecasz agentowi poprawkę błędu. Po czym poznasz, że działa? Skill diagnostyczny prowadzi od odtworzenia błędu przez ustalenie przyczyny do powtórzenia tej samej próby po poprawce. Jeśli zlecasz tylko diagnozę, agent ma zostawić kod bez zmian.

```mermaid
flowchart LR
    A[Cel] --> B[Analiza] --> C[Kod] --> D[Testy] --> E[Review] --> F[PR]
    E -->|Poprawki| C
```

Możesz użyć jednego skilla. Przy większej zmianie przyda się plan, a po wdrożeniu sprawdzenie działającej wersji. O tym, co wolno wykonać, decydują [udzielone zgody i reguły projektu](docs/authorization.md).

## Szybki start

### Bez instalacji

Po sklonowaniu repozytorium uruchom w jego katalogu głównym dwa polecenia. Potrzebujesz Pythona 3.11 lub nowszego.

```sh
python examples/csv-export/export_codes.py
python -B -m unittest discover -s examples/csv-export -v
```

Sprawdź, czy `"B,2"` pozostaje jednym polem i czy przechodzą trzy testy. [Przykład od wymagania do PR](examples/csv-export/) zawiera polecenia dla agenta, kryteria odbioru i wynik review.

### Z agentem

Wybierz jeden z klientów. Do instalacji z GitHuba potrzebujesz Gita i dostępu do repozytorium. Obie wersje językowe używają `dev-flow@df`. Jeśli masz już źródło `df`, sprawdź jego adres przed instalacją. Dla każdej wersji użyj osobnego profilu.

Masz już `dev-flow@aew`? Najpierw [przejdź na dev-flow@df](docs/migration-0.6.0.md).

**Codex CLI** · [Instalacja, aktualizacja i PowerShell](docs/plugin-installation.md)

```sh
codex plugin marketplace add Grzejszczyk/dev-flow-pl --ref main
codex plugin add dev-flow@df
codex plugin list --marketplace df --json
```

**Claude Code** · [Instalacja i reguły projektu](docs/claude-code.md)

```sh
claude plugin marketplace add Grzejszczyk/dev-flow-pl
claude plugin install dev-flow@df
claude plugin details dev-flow
```

Otwórz nową sesję. W katalogu [przykładowego rejestru](evals/fixtures/entries/) wypróbuj polecenie bez podawania nazwy skilla.

> Przeanalizuj dodanie eksportu CSV. Podaj kryteria odbioru dla przecinków i cudzysłowów. Na razie nie zmieniaj plików.

Oczekuj analizy i braku zmian w plikach. Aby wskazać skill wprost, poprzedź polecenie `$dev-flow:df-analyze-change` w Codex lub `/dev-flow:df-analyze-change` w Claude Code.

## Skille

| Zadanie | Skill |
| --- | --- |
| Zbuduj i uruchom nową aplikację | [df-create-application](skills/df-create-application/SKILL.md) |
| Dostosuj standard do istniejącego projektu | [df-setup-project](skills/df-setup-project/SKILL.md) |
| Ustal zakres, ryzyko i kryteria odbioru | [df-analyze-change](skills/df-analyze-change/SKILL.md) |
| Zapisz plan w repozytorium lub w rozmowie | [df-plan-change](skills/df-plan-change/SKILL.md) |
| Dodaj funkcję, popraw błąd lub wykonaj refaktoryzację | [df-implement-change](skills/df-implement-change/SKILL.md) |
| Odtwórz problem i ustal przyczynę | [df-debug-change](skills/df-debug-change/SKILL.md) |
| Sprawdź konkretną zmianę pod kątem regresji | [df-review-change](skills/df-review-change/SKILL.md) |
| Zweryfikuj zmianę i przygotuj pull request | [df-prepare-pr](skills/df-prepare-pr/SKILL.md) |

## Co pokazały próby?

W [polskim pilotażu migracji](docs/pilot-2026-12-15.md) wszystkie rozwiązania przeszły własne testy. Osobne porównanie danych wykryło utratę precyzji. Przed doprecyzowaniem instrukcji pełną precyzję zachowały **3 z 6** rozwiązań, po zmianie **6 z 6**. Próba była za mała, żeby przypisać różnicę wyłącznie instrukcji.

W [porównaniu PL i EN](docs/pilot-pl-en-0.5.1.md) obie wersje spełniły kryteria analizy, review i implementacji przy jawnym wyborze skilla. [Testy instalacji](docs/installation-checks.md) i [30 scenariuszy](evals/README.md) opisują osobne kontrole.

## Dalsze plany

Chcemy sprawdzić automatyczny dobór skilli na większej próbie, porównać obie wersje przy migracjach danych i zebrać doświadczenia z innych projektów. [Zgłoś przypadek lub propozycję](CONTRIBUTING.md).

## Weryfikacja repozytorium

```sh
python scripts/validate.py
python scripts/validate_evals.py
python -m unittest discover -s tests -v
git diff --check
```

Kontrole działają lokalnie. Sprawdzają strukturę, katalogi pluginu i walidatory. [Zachowanie agenta](docs/pilot.md) wymaga osobnych prób.

[Przebieg pracy](docs/workflow.md) · [Adopcja](docs/adoption.md) · [Weryfikacja](docs/verification.md) · [Dobór modelu](docs/model-guidance.md) · [Szablony](templates/) · [Wersje językowe](docs/translation.md)
