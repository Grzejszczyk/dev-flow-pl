# Historia zmian

Numery oznaczają wersje pakietu dev-flow. Stan publikacji sprawdzisz w [wydaniach GitHub](https://github.com/Grzejszczyk/dev-flow-pl/releases). Wersje językowe mają osobne identyfikatory commitów.

## 0.6.0

- **Zmiana wymagająca migracji.** Marketplace `aew` zmienił nazwę na `df`. Zainstaluj `dev-flow@df` zgodnie z [instrukcją migracji i powrotu](docs/migration-0.6.0.md).
- Osiem skilli, ich katalogi oraz pliki przypadków mają teraz prefiks `df-` zamiast `aew-`. Zaktualizuj zapisane wywołania i ścieżki. Procedury i zakres zgód pozostały takie same.
- Walidatory sprawdzają nowy prefiks i obie nazwy marketplace. [Weryfikacja instalacji](docs/installation-checks.md) obejmuje Codex i Claude Code.

## 0.5.1

- Przy migracjach [skill implementacji](skills/df-implement-change/SKILL.md) wymaga porównania także niezmienianych pól i rekordów. Obejmuje to wartości podatne na utratę precyzji.
- Dodano [porównanie modeli](docs/pilot-2026-12-15.md), [wskazówki do zlecania zadań](docs/model-guidance.md) i [wyniki prób PL i EN](docs/pilot-pl-en-0.5.1.md).
- Przygotowano równoległe przewodniki instalacji, [działający przykład CSV](examples/csv-export/), szablony zgłoszeń i kontrolę struktury obu repozytoriów. Katalog Claude wskazuje wersję z manifestu pakietu.
- Zachowano identyfikator `dev-flow@aew` i wszystkie osiem nazw skilli. Do testowania obu języków obok siebie użyj osobnych profili.

## 0.5.0

W polskiej linii źródłowej dodano [tworzenie aplikacji](skills/df-create-application/SKILL.md), sprawdzanie działającego interfejsu i zasady doboru zależności. [Zmiana źródłowa](https://github.com/Grzejszczyk/dev-flow-pl/pull/10) opisuje początek tej wersji.
