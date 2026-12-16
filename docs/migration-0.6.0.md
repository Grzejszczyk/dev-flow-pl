# Przejście z dev-flow 0.5.1 na 0.6.0

Marketplace zmienia nazwę z `aew` na `df`. Nowy identyfikator to `dev-flow@df`. Wszystkie osiem skilli ma prefiks `df-`. Samo odświeżenie starego źródła nie wystarczy do zmiany identyfikatora. Przy pierwszej instalacji przejdź do [szybkiego startu](../README.md#szybki-start).

## Przed zmianą

1. Wybierz poniżej swojego klienta. Sprawdź listy źródeł i pluginów. Zapisz dotychczasowy adres, pełny SHA, zakres instalacji i wersję. Przykłady dotyczą instalacji użytkownika z dedykowanego katalogu `aew`.
2. Upewnij się, że `aew` należy do tej instalacji i zawiera tylko dev-flow. Jeśli widzisz inny zakres, dodatkowe pluginy lub istniejący katalog `df`, sprawdź ich pochodzenie. Nie usuwaj współdzielonego źródła. Do niezależnej próby użyj osobnego profilu.
3. Zastąp `FULL_SHA` pełnym SHA sprawdzonej wersji 0.6.0 z `Grzejszczyk/dev-flow-pl`. Przed usunięciem poprzedniej instalacji sprawdź dostęp do nowej rewizji, jej `plugin.json` i obu katalogów marketplace. Wykonuj polecenia pojedynczo. Po błędzie zatrzymaj się i ponownie odczytaj listy.

## Codex

```sh
codex plugin marketplace list --json
codex plugin list --marketplace aew --json
```

Po sprawdzeniu źródła i zakresu wykonaj migrację.

```sh
codex plugin remove dev-flow@aew --json
codex plugin marketplace remove aew --json
codex plugin marketplace add Grzejszczyk/dev-flow-pl --ref FULL_SHA --json
codex plugin add dev-flow@df --json
codex plugin list --marketplace df --json
```

Potwierdź wersję `0.6.0`, `installed: true` i `enabled: true`. [Instrukcja Codex](plugin-installation.md) opisuje też pracę ze śledzoną gałęzią.

## Claude Code

```sh
claude plugin marketplace list
claude plugin list
```

Przy instalacji użytkownika ogranicz operację do zakresu `user` i zachowaj dane pluginu.

```sh
claude plugin uninstall dev-flow@aew --scope user --keep-data
claude plugin marketplace remove aew --scope user
claude plugin marketplace add Grzejszczyk/dev-flow-pl#FULL_SHA
claude plugin install dev-flow@df --scope user
claude plugin list
claude plugin details dev-flow
```

Sprawdź wersję `0.6.0` i stan aktywny. [Instrukcja Claude Code](claude-code.md) opisuje też odświeżanie pluginu.

## Kontrola po zmianie

Otwórz nową sesję. Sprawdź [osiem nazw](../README.md#skille) z prefiksem `dev-flow:df-`. W zapisanych poleceniach i regułach projektu zastąp np. `$dev-flow:aew-analyze-change` przez `$dev-flow:df-analyze-change` w Codex lub `/dev-flow:aew-analyze-change` przez `/dev-flow:df-analyze-change` w Claude Code. Stare nazwy nie są aliasami. Osobno zaktualizuj samodzielnie skopiowane skille i odwołania do ich ścieżek. Unikaj dublowania kopii z pluginem.

## Powrót do 0.5.1

Najpierw sprawdź bieżący stan. Jeżeli pozostał tylko stary katalog, zainstaluj brakujący `dev-flow@aew` z właściwej rewizji. Aby wycofać pełną migrację, usuń wyłącznie instalację `dev-flow@df` i jej dedykowany katalog `df` tymi samymi poleceniami co wyżej, podstawiając nowe nazwy. Następnie dodaj zapisane źródło ze starym SHA i zainstaluj `dev-flow@aew`. Sprawdzona rewizja PL 0.5.1 to `e6503b75b735a22c5ef9a77ad0d2ec8dfa6ad152`. Przywróć stare wywołania i sprawdź `dev-flow:aew-` w nowej sesji.
