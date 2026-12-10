# Plan wdrożenia lib-vlm

Realizacja etapami, po potwierdzeniu przypadku użycia u odbiorcy.

| Etap | Cel | Kryterium ukończenia | Status |
| --- | --- | --- | --- |
| V0 | Jedna architektura LLM/VLM i dokumentacja | Repo, moduły, zakres, kontrakt, ryzyka | IN_PROGRESS |
| V1 | Minimalny `core` | Typy żądań/odpowiedzi, błędy, testy kontraktowe | NOT_STARTED |
| V2 | Jeden lokalny provider | Jeden przebieg wymagany przez benchmark odbiorcy, test offline | NOT_STARTED |
| V3 | `vision` i `audio` | Jawne możliwości modelu; rozszerzenia tylko przy wykazanej potrzebie | NOT_STARTED |
| V4 | Integracja z konsumentami | Jeden E2E u potwierdzonego odbiorcy i test czystej instalacji | NOT_STARTED |

Biblioteka nie implementuje kolejki zadań, agentów ani automatycznego routingu modeli. Wydanie, Pages i dostęp do danych wrażliwych mają osobne bramki.

Najpierw benchmark odbiorcy, potem minimalny kontrakt i adapter. Kolejne modalności nie są warunkiem pierwszego E2E. Przegląd PR i wyniki CI nie oznaczają wdrożenia modelu. Status docelowo aktualizowany na podstawie testów i SHA.

## Najbliższe pakiety prac

**Wersja planu:** 1.1.0 · **Data:** 2026-12-03 · **Priorytet:** P2 (po potwierdzeniu benchmarku odbiorcy)

### Stan i dowody

[ARC-XR](https://github.com/MatPomGit/arc-xr/blob/9aafd33d065e755e75a92426c9a3ca64c6e22161/AUTOPILOT_PLAN.md) przewiduje Python/VLM dla P04/P05. AAL-P02 nie potrzebuje VLM do wariantu podstawowego.

### Następny pakiet prac

Jeżeli P04/P05 wystartuje, zacząć od jednego benchmarku obrazu/ROI i śladu dowodowego u odbiorcy. Nie budować ogólnej biblioteki czatu ani dodatkowej orkiestracji jako warunku.

### Kryterium odbioru

Zapisać dokładne rewizje, polecenie i zakres faktycznie wykonanego testu. Walidacja sprzętu, zgoda na badanie i wydanie pozostają odrębnymi bramkami, jeśli dotyczą zadania.

## MVP 1.0.0

Zaimplementowano pierwsze typy i transport. Testy lokalnej ścieżki protokołu korzystają z zaślepki. Pozostaje walidacja w odizolowanym runtime z potwierdzonym odbiorcą na syntetycznej próbce.
