# Instalacja dev-flow w Claude Code

Jeżeli używasz `dev-flow@aew`, najpierw wykonaj [migrację do 0.6.0](migration-0.6.0.md). Poniższe polecenia dotyczą źródła `df`.

W terminalu sprawdź `claude --version` i `claude plugin --help`. Potrzebujesz obsługi pluginów, Gita i dostępu do repozytorium. Dla źródła prywatnego sprawdź, czy Git może pobrać pliki z użyciem istniejących poświadczeń.

## Instalacja z GitHuba

Obie wersje używają nazwy `dev-flow@df`. Sprawdź pochodzenie istniejącego katalogu poleceniem `claude plugin marketplace list`. Do jednoczesnych testów użyj osobnych profili. [Szybki start](../README.md#szybki-start) pokazuje instalację z terminala. Domyślnie plugin będzie dostępny dla użytkownika w kolejnych projektach.

W sesji Claude Code od wersji 2.1.275 możesz też zainstalować plugin jednym poleceniem.

```text
/plugin install dev-flow --marketplace Grzejszczyk/dev-flow-pl
```

Aby przypiąć rewizję w wersji obsługującej pełne SHA, użyj w terminalu `claude plugin marketplace add Grzejszczyk/dev-flow-pl#FULL_SHA`, podstawiając pełny SHA z tego repozytorium. Następnie wykonaj `claude plugin install dev-flow@df`.

## Sprawdzenie i aktualizacja

```sh
claude plugin list
claude plugin details dev-flow
```

Sprawdź wersję i osiem [skilli](../README.md#skille). Rozpocznij nową sesję lub wykonaj `/reload-plugins`. Wpisz `/dev-flow:` i sprawdź podpowiedzi. W katalogu przykładowego rejestru wypróbuj polecenie.

```text
/dev-flow:df-analyze-change Przeanalizuj eksport CSV bez edycji plików.
```

Aby pobrać zmiany ze śledzonej gałęzi, wykonaj poniższe polecenia. Po aktualizacji rozpocznij nową sesję i powtórz kontrolę.

```sh
claude plugin marketplace update df
claude plugin update dev-flow@df
```

## Reguły projektu

[Katalog Claude](../.claude-plugin/marketplace.json) wskazuje katalog główny. Codex i Claude Code czytają te same pliki z katalogu `skills/`. Utrzymuj reguły projektu w jego `AGENTS.md`. Aby wczytać je w Claude Code, dopisz import do sąsiedniego `CLAUDE.md`, zachowując istniejące instrukcje.

```text
@AGENTS.md
```

Zobacz [plik w tym repozytorium](../CLAUDE.md). W nowej sesji sprawdź wczytane pliki poleceniem `/memory`. Wybór szablonów i dostosowanie standardu opisuje [adopcja](adoption.md).

## Próba lokalna

W katalogu repozytorium wykonaj `claude plugin validate .`. W osobnym profilu możesz dodać katalog przez `claude plugin marketplace add ./` i zainstalować plugin. [Wyniki instalacji](installation-checks.md) oraz [scenariusze doboru skilli](../evals/README.md) odpowiadają na różne pytania.

[Zarządzanie pluginami](https://code.claude.com/docs/en/plugins/install) · [Instrukcje projektu](https://code.claude.com/docs/en/memory) · [Marketplace](https://code.claude.com/docs/en/plugins/create-marketplace)
