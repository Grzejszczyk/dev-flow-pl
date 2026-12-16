# Instalacja i wykrywanie skilli w dev-flow 0.5.1

16 grudnia 2026 r. pobraliśmy obie wersje z GitHuba w czterech oddzielnych profilach na Windows. Każdy klient zainstalował `dev-flow@aew` i odczytał osiem skilli.

| Klient | PL | EN | Dowód |
| --- | --- | --- | --- |
| Codex CLI 0.178.0-alpha.5 | 8/8 | 8/8 | `installed: true`, `enabled: true`, `skills/list` |
| Claude Code 2.1.349 | 8/8 | 8/8 | `plugin validate`, `plugin list`, `plugin details dev-flow` |

## Przebieg

1. W każdym języku pobraliśmy źródło z `main`. Sprawdzone rewizje PL i EN zawiera [tabela wersji](translation.md). Dla Codex użyliśmy nowych katalogów `CODEX_HOME`, dla Claude Code osobnych `CLAUDE_CONFIG_DIR`. Wersja prywatna wymagała dostępu przez Git.
2. Wykonaliśmy polecenia z [szybkiego startu](../README.md#szybki-start). Uruchomiliśmy nowy proces Codex App Server w innym katalogu. Po `initialize` i `initialized` wywołaliśmy `skills/list` z `forceReload`. W Claude sprawdziliśmy listę komponentów w nowym procesie.
3. Odświeżyliśmy źródło w Codex przez `codex plugin marketplace upgrade aew --json`. W Claude Code wykonaliśmy `claude plugin marketplace update aew` oraz `claude plugin update dev-flow@aew`. Po aktualizacji sprawdziliśmy aktywne ścieżki instalacji i sumy SHA-256 wszystkich 19 plików skilli po ujednoliceniu CRLF do LF. W czterech konfiguracjach pliki odpowiadały źródłom.

## Wersja po aktualizacji

W pierwotnych rewizjach Claude Code przy pierwszej instalacji pokazał `0.5.1`, a po odświeżeniu krótki SHA. Zawartość skilli się nie zmieniła. Dodaliśmy numer wersji do wpisu pluginu w katalogu Claude oraz kontrolę zgodności z `plugin.json`.

## Ograniczenia

Wykrycie skilli w kliencie nie przesądza, który skill model wybierze dla swobodnego polecenia. Nie ocenialiśmy tu doboru przez model, pracy na innych systemach ani instalacji w publicznym katalogu. [Próby wykonania](pilot-pl-en-0.5.1.md) wskazywały konkretny skill. [Katalog ewaluacyjny](../evals/README.md) opisuje osobną procedurę doboru.

[Codex](plugin-installation.md) · [Claude Code](claude-code.md) · [Historyczna próba 0.1.0](plugin-verification.md)
