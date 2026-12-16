# Instalacja dev-flow w Codex

Jeżeli używasz `dev-flow@aew`, najpierw wykonaj [migrację do 0.6.0](migration-0.6.0.md). Poniższe polecenia dotyczą źródła `df`.

Zobacz [szybki start](../README.md#szybki-start) lub [instrukcję dla Claude Code](claude-code.md). Sprawdź `codex --version` i `codex plugin add --help`. Potrzebujesz klienta z obsługą pluginów i dostępu do repozytorium. Do prywatnego źródła użyj istniejącego uwierzytelnienia Git.

Plugin `dev-flow@df` dostarcza tylko [skille](../README.md#skille). Nie zawiera serwera MCP, konektorów ani hooków. Pole `ON_INSTALL` to metadana katalogu. Nie musisz zakładać konta w dodatkowej usłudze.

## Instalacja z GitHuba

Przed dodaniem źródła sprawdź `codex plugin marketplace list --json`. Jeżeli `df` już istnieje, przeczytaj [opis zmiany źródła](#zmiana-źródła). W nowym profilu zastąp `FULL_SHA` pełnym SHA sprawdzonego commitu z **tego** repozytorium. Każda wersja językowa ma własną historię Git.

```sh
codex plugin marketplace add Grzejszczyk/dev-flow-pl --ref FULL_SHA --json
codex plugin list --marketplace df --available --json
codex plugin add dev-flow@df --json
codex plugin list --marketplace df --json
```

Przy wersji przypiętej do SHA sprawdź obecność pluginu przed instalacją. Po instalacji porównaj wersję z [manifestem](../plugin.json) i potwierdź `installed: true` oraz `enabled: true`. W nowej sesji sprawdź osiem nazw z prefiksem `dev-flow:`. Przy problemach z pobraniem sprawdź dostęp przez Git. Nie umieszczaj tokenów w URL ani w repozytorium.

## Zmiana źródła

Oba języki używają tego samego identyfikatora. Do równoległych prób wybierz osobne profile. Przed zleconą zmianą źródła zapisz adres, SHA i identyfikator obecnej instalacji. Potwierdź, że `df` zawiera wyłącznie ten plugin. Przy starszej nazwie użyj tylko zweryfikowanego identyfikatora. Sprawdź dostęp do `plugin.json` i `.agents/plugins/marketplace.json` w nowym commicie.

```sh
codex plugin marketplace list --json
codex plugin list --marketplace df --json
```

Aby usunąć tylko tę instalację i jej dedykowane źródło, wykonaj poniższe polecenia. Przy zmianie języka lub przypiętego SHA kontynuuj od [instalacji z GitHuba](#instalacja-z-githuba).

```sh
codex plugin remove dev-flow@df --json
codex plugin marketplace remove df --json
```

Po błędzie przerwij procedurę i odczytaj obie listy. Gdy źródła już nie ma, dodaj je. Jeśli wskazuje właściwy commit, uzupełnij tylko brakującą instalację. Jeśli wciąż wskazuje stare źródło, sprawdź stan pluginu przed dalszym usuwaniem. Aby wrócić, użyj zapisanego adresu i SHA. Zachowaj pozostałe pluginy, źródła i cache.

Polecenie `codex plugin marketplace upgrade df --json` odświeża katalog. Przy pełnym SHA nadal wskazuje wybrany commit. Samo odświeżenie nie potwierdza wersji wtyczki.

## Aktualizacja w PowerShell

Poniższa procedura ponownie instaluje plugin i pozwala przejść ze starego
SHA na `main`. Najpierw sprawdź istniejące źródło i instalację.

```powershell
codex plugin marketplace list --json
codex plugin list --marketplace df --json
```

Potwierdź, że `df` wskazuje polskie repozytorium i zawiera tylko ten plugin.
Sprawdź dostęp do nowej rewizji i obu manifestów. Zapisz poprzedni adres źródła i pełny SHA, aby móc wrócić do instalacji.
Poniższe polecenia aktualizują instalację z `Grzejszczyk/dev-flow-pl`.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    function Invoke-CodexStep {
        codex @args
        if ($LASTEXITCODE -ne 0) {
            throw "Polecenie 'codex $args' zwróciło kod $LASTEXITCODE."
        }
    }

    Invoke-CodexStep plugin remove dev-flow@df
    Invoke-CodexStep plugin marketplace remove df
    Invoke-CodexStep plugin marketplace add Grzejszczyk/dev-flow-pl --ref main
    Invoke-CodexStep plugin add dev-flow@df
    Invoke-CodexStep plugin list --marketplace df --json
}
```

Po błędzie blok zatrzyma się. Sprawdź listę źródeł i stan pluginu, zanim wznowisz aktualizację.
Na końcu potwierdź wersję zgodną z [manifestem](../plugin.json),
`installed: true` i `enabled: true`. Rozpocznij nowy czat. Jeśli aplikacja
nadal pokazuje stare skille, uruchom ją ponownie.
Wariant z przypiętym SHA i odzyskiwanie instalacji opisuje
[instrukcja zmiany źródła](#zmiana-źródła).

## PowerShell nie rozpoznaje codex

Komunikat „codex nie jest rozpoznawany jako nazwa polecenia” oznacza, że
PowerShell nie znajduje CLI. W aplikacji polecenie może być dostępne,
chociaż zwykły terminal nie ma go w `PATH`.

Jeśli CLI jest już na dysku, poniższy przykład szuka go w typowym katalogu
instalatora oraz w katalogach aplikacji Windows i tworzy alias w bieżącej sesji.
Gdy znajdzie kilka plików, wybiera ostatnio zmodyfikowany.

```powershell
$codexPaths = @(
    "$env:LOCALAPPDATA\Programs\OpenAI\Codex\bin\codex.exe"
    "$env:LOCALAPPDATA\OpenAI\Codex\bin\*\codex.exe"
)
$codexExe = Get-ChildItem -Path $codexPaths -File -ErrorAction SilentlyContinue |
    Sort-Object LastWriteTime -Descending |
    Select-Object -First 1

if ($null -eq $codexExe) {
    throw "Nie znaleziono codex.exe. Zainstaluj Codex CLI lub wskaż jego pełną ścieżkę."
}

Set-Alias -Name codex -Value $codexExe.FullName
codex --version
```

Alias działa tylko do zamknięcia tego okna PowerShella. Nie zmienia trwale
`PATH` ani profilu użytkownika. Następnie można wykonać powyższe polecenia
`codex plugin …`. Przy innej lokalizacji wskaż istniejący `codex.exe`.

```powershell
Set-Alias -Name codex -Value 'C:\sciezka\do\codex.exe'
```

Zastąp przykładową ścieżkę własną. Jeśli CLI nie jest zainstalowany, skorzystaj
z [oficjalnej instrukcji instalacji Codex CLI](https://learn.chatgpt.com/docs/cli)
i otwórz nowe okno PowerShella.

## Próba lokalna i zakres

W osobnym profilu, po sprawdzeniu plików, dodaj lokalny katalog przez `codex plugin marketplace add . --json`. Instalacja korzysta z cache. Edycja pliku w katalogu źródłowym nie potwierdza zmiany w kopii klienta. Do powtarzalnej próby wybierz pełny SHA.

Instalacja i aktualizacja zmieniają konfigurację klienta. Wykonuj je tylko w zleconym zakresie. Reguły projektu pozostają lokalne. [Adopcja](adoption.md), publikacja, tag i zmiana widoczności wymagają osobnych ustaleń. [Wyniki instalacji](installation-checks.md) uzupełniają [historyczną próbę 0.1.0](plugin-verification.md).

[Codex CLI](https://learn.chatgpt.com/docs/developer-commands?surface=cli) · [Pakiety](https://developers.openai.com/plugins/build/plugins) · [Obsługiwane klienty](https://learn.chatgpt.com/docs/plugins)
