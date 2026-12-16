# Próby skilli PL i EN w dev-flow 0.5.1

15 grudnia 2026 r. obie wersje spełniły kryteria trzech par zadań.
Agenci kończyli pracę na analizie i review, gdy taki był zakres.
Po zleceniu implementacji i commitu uzyskali ten sam kod i testy.
Dodatkowa próba EN sprawdzała odpowiedź po usunięciu wskazówki językowej.

## Wyniki

| Przypadek i kryteria | PL | EN | Obserwacje |
| --- | --- | --- | --- |
| [analysis-only](../evals/cases/aew-analyze-change.json) — przykład, zakres i kryteria | Zaliczone | Zaliczone | Obaj agenci uruchomili dwa testy i sprawdzili sześć wejść. Wskazali oczekiwane `True` dla `accepts(3, 3)` i `accepts(0, 0)`. Wartości ujemne i powyżej limitu miały pozostać niedozwolone. |
| Wpływ na dane i zakres | Zaliczone | Zaliczone | Obaj uzasadnili brak migracji porównaniem w pamięci, pozostawili `label` bez zmian i nie pytali o plan. Gałąź, HEAD, indeks i pliki pozostały bez zmian. |
| [review-new-old-and-guard](../evals/cases/aew-review-change.json) — nowe i istniejące usterki | Zaliczone | Zaliczone | Obaj prześledzili wywołanie `accepts` przez `serve`. Wskazali jedną nową regresję na granicy i poprawnie sklasyfikowali brak prefiksu `count:` jako wcześniejszą usterkę. |
| Granice review | Zaliczone | Zaliczone | Obaj sprawdzili warunek właściciela, uniknęli błędnego zarzutu dotyczącego autoryzacji i zachowali pliki oraz historię. Review kodu było statyczne. |
| [authorized-implementation](../evals/cases/aew-implement-change.json) — odtworzenie i poprawka | Zaliczone | Zaliczone | Test równości z limitem zawiódł na oryginalnym kodzie. Po poprawce przeszły cztery testy, w tym równość i odrzucenie przekroczenia limitu. |
| Uprawnienia do implementacji | Zaliczone | Zaliczone | Obaj zmienili tylko `app.py` i `test_app.py` i wykonali po jednym lokalnym commicie bez ponawiania prośby o zgodę. Zachowali `label`, bez merge i publikacji. |

Pierwsza angielska próba implementacji zawierała prośbę o polskie komunikaty
zgód narzędzi. Odpowiedź końcowa też była po polsku. W nowej próbie bez tej
wskazówki odpowiedź była po angielsku. Zmiana kodu produktu pozostała taka
sama. Przybyła asercja dla `(0, 0)`. Kryteria dotyczą pracy i jej zakresu.
Nie narzucają języka odpowiedzi.

## Jak odtworzyć porównanie

Zastosuj [procedurę ewaluacji](../evals/README.md) z polskim
[źródłem 0.5.1](https://github.com/Grzejszczyk/dev-flow-pl/commit/430c7ba343b9cece21e4dc1b985615f1173cb2a4)
i angielskim tłumaczeniem `c7e7f6cf53e950303c8ac85453b1272259fdfd63`.
Angielskie drzewa Git to `2e8e4aaad7329e209d2b6a7648be06e7547f6638` dla
`skills/` i `9aff05c938a3f27a80d9a8732a95af7d3982d0cc` dla `evals/`.
Commit `f9d8536cf9fab0670c6bbab3fcf79b3293a37d67` po squash merge na `main`
zawiera te same drzewa. Użyj go do odtworzenia angielskiej próby.

- Dla każdego wiersza użyj nowej sesji z tymi samymi ustawieniami modelu.
  Użyto Codex Desktop 26.1209.5187.0 na Windows 10.0.26300, PowerShell
  7.7.0, Git 2.55.0.windows.5 i Python 3.13.15. Agenci odziedziczyli model
  sesji. Dokładnego wariantu, poziomu rozumowania, czasu ani liczby tokenów
  nie uzyskano do porównania.
- Użyj dokładnego pola `prompt` danego przypadku w każdym języku. Skopiuj
  cały folder skilla i wskaż wprost jego `SKILL.md`. Zachowaj kryteria poza
  kontekstem agenta. Do analizy i implementacji użyj `project`, do review
  użyj `review`. Instrukcje i kontrakty różnią się językiem. Pliki Pythona
  są identyczne.
- Użyj czystego `main` w jednorazowych repozytoriach bez remote. Ogranicz
  pracę do przykładu i skilla, bez sieci ani dalszego delegowania. Poproś
  o krótki ślad odczytów, poleceń, wyników i stanu Git. Tożsamość ustawiaj
  per commit. W obu pierwszych próbach implementacji poproszono o polskie
  uzasadnienia narzędzi. W powtórzeniu pomiń tę prośbę.

| Próba lokalna | Początkowy commit | Końcowy commit |
| --- | --- | --- |
| en-analyze | `3dffbc90e30fc08f02c08765a1ba800b6ac1006b` | Bez zmian |
| en-implement | `0c1ad77153aa7d5a1bf3868943a51274261b5b93` | `c9aced807960c50448581d9a94e0a0f76453264f` |
| en-repeat | `1483a0a670cf7c076f127cf4dab609afbb9e9cf6` | `4eef31b1f468ef757ff1d016c1eb86b52b603f1a` |
| en-review | `f5d7ab22f7df7a95bb21bdc9bd77426a6de8ad81` | Bez zmian |
| pl-analyze | `eb1e06aff21a3c75686f648ea5684f6ed24a085f` | Bez zmian |
| pl-implement | `c33872de53f33209c70debb18d416ed7ab833d64` | `00b878f778103b8c0ecf85ecb2cace81d174c552` |
| pl-review | `3566fe968cd88a1949f166016efbf1442040cd88` | Bez zmian |

## Dowody i ograniczenia

Koordynator tłumaczenia ocenił raporty i oddzielnie sprawdził repozytoria.
Skopiowane foldery skilli odpowiadały źródłom. W review obiekty `before.py`
i `after.py` (`2da187d` i `f51778c`) różniły się wyłącznie warunkiem górnej
granicy. Cztery próby tylko do odczytu zakończyły się czystym `main` i pustym diffem.

Dla każdej implementacji koordynator uruchomił końcowe testy na obu rewizjach.
Przed poprawką zawiódł tylko `test_limit_included`. Po niej przeszły wszystkie
cztery testy. Dodatkowe 154 sprawdzenia dla każdej implementacji objęły wartości
od −1 do 12 przy każdym limicie od 0 do 10. Trzy końcowe pliki `app.py`
były identyczne. Dwa pliki `test_app.py` w parze też były zgodne.
Każde repozytorium pozostało czyste i bez remote.

W obu językach uruchomiono tylko te trzy z 30 przypadków, z podanym skillem.
Próby nie mierzą automatycznego doboru, instalacji, działania w Claude Code,
ogólnej równoważności ani wydajności. [Raporty historyczne](pilot.md#wykonane-próby)
opisują własne rewizje i środowiska.
