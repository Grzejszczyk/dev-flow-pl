# Instalacja i wykrywanie skilli

## Weryfikacja 0.6.0

Sprawdź świeżą instalację i [migrację z 0.5.1](migration-0.6.0.md) dla obu języków w osobnych profilach Codex i Claude Code. Potwierdź wersję, osiem nazw `dev-flow:df-*` i zgodność plików skilli po odświeżeniu.

## Wyniki historyczne dla 0.5.1

Poniższy raport dotyczy `dev-flow@aew` i instrukcji z badanej rewizji. Aktualne polecenia instalacji używają innych nazw.

16 grudnia 2026 r. pobraliśmy obie wersje z GitHuba w czterech oddzielnych profilach na Windows. Każdy klient zainstalował `dev-flow@aew` i odczytał osiem skilli.

| Klient | PL | EN | Dowód |
| --- | --- | --- | --- |
| Codex CLI 0.178.0-alpha.5 | 8/8 | 8/8 | `installed: true`, `enabled: true`, `skills/list` |
| Claude Code 2.1.349 | 8/8 | 8/8 | `plugin validate`, `plugin list`, `plugin details dev-flow` |

### Przebieg

1. W każdym języku pobraliśmy źródło z `main`. Sprawdzone rewizje PL i EN zawiera [tabela wersji](translation.md). Dla Codex użyliśmy nowych katalogów `CODEX_HOME`, dla Claude Code osobnych `CLAUDE_CONFIG_DIR`. Wersja prywatna wymagała dostępu przez Git.
2. Wykonaliśmy polecenia z [szybkiego startu](../README.md#szybki-start). Uruchomiliśmy nowy proces Codex App Server w innym katalogu. Po `initialize` i `initialized` wywołaliśmy `skills/list` z `forceReload`. W Claude sprawdziliśmy listę komponentów w nowym procesie.
3. Odświeżyliśmy źródło w Codex przez `codex plugin marketplace upgrade aew --json`. W Claude Code wykonaliśmy `claude plugin marketplace update aew` oraz `claude plugin update dev-flow@aew`. Po aktualizacji sprawdziliśmy aktywne ścieżki instalacji i sumy SHA-256 wszystkich 19 plików skilli po ujednoliceniu CRLF do LF. W czterech konfiguracjach pliki odpowiadały źródłom.

### Wersja po aktualizacji

W pierwotnych rewizjach Claude Code przy pierwszej instalacji pokazał `0.5.1`, a po odświeżeniu krótki SHA. Zawartość skilli się nie zmieniła. Dodaliśmy numer wersji do wpisu pluginu w katalogu Claude oraz kontrolę zgodności z `plugin.json`.

### Powtórzenie z poprawionym katalogiem

W obu narzędziach pobraliśmy z GitHuba wersje do przeglądu, wskazując pełny SHA każdego commitu.
Po odświeżeniu Claude Code nadal pokazywał `0.5.1` w obu językach.
W każdej z czterech prób wykryto osiem skilli. Wszystkie 19 plików
odpowiadało właściwej wersji językowej. Poniższe SHA dotyczą prób sprzed
squash merge. Do ponownego testu wybierz dostępny commit z takimi samymi
manifestami i katalogiem `skills/`.

| Język | Sprawdzony commit | Próba w Codex |
| --- | --- | --- |
| PL | `20eed8269b595ac0a8c766b366131c3b5fa2e9e4` | Przejście z `0.5.0` przez usunięcie testowego źródła i ponowną instalację |
| EN | `9924f84e2c9cb97480f0dc3e9fc527d024b073df` | Nowy profil, instalacja i odświeżenie |

Punktem wyjścia dla aktualizacji PL był commit `d2bf455c0d3bec842af9bb5e4e374587e9f3612f`.
Wersja EN zaczyna się od `0.5.1`, więc nie sprawdziliśmy w niej przejścia z `0.5.0`.
W Claude Code sprawdziliśmy odświeżenie bieżącej wersji w obu językach.

### Ograniczenia

W każdym języku sprawdziliśmy statycznie 17 poleceń, które powinny uruchomić dany skill, oraz 19, które nie powinny go uruchamiać. Wykrycie skilli w kliencie nie przesądza, który skill model wybierze dla swobodnego polecenia. Nie ocenialiśmy tu doboru przez model, pracy na innych systemach ani instalacji w publicznym katalogu. [Próby wykonania](pilot-pl-en-0.5.1.md) wskazywały konkretny skill. [Katalog ewaluacyjny](../evals/README.md) opisuje osobną procedurę doboru.

[Codex](plugin-installation.md) · [Claude Code](claude-code.md) · [Historyczna próba 0.1.0](plugin-verification.md)
