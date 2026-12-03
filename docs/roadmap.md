# Plan wdrożenia lib-vlm

Realizacja etapami, bez budowy drugiego systemu agentowego.

| Etap | Cel | Kryterium ukończenia | Status |
| --- | --- | --- | --- |
| V0 | Jedna architektura LLM/VLM i dokumentacja | Repo, moduły, zakres, kontrakt, ryzyka | IN_PROGRESS |
| V1 | Minimalny `core` | Typy żądań/odpowiedzi, błędy, testy kontraktowe | NOT_STARTED |
| V2 | Jeden lokalny provider | Odkrycie modelu, inferencja tekstu, test offline i live | NOT_STARTED |
| V3 | `vision` i `audio` | Jawne capabilities, testy obrazu, wideo i audio | NOT_STARTED |
| V4 | Integracja z konsumentami | Jeden E2E z Research Autopilot, test clean-install | NOT_STARTED |

Biblioteka nie implementuje kolejki zadań, agentów ani automatycznego routingu modeli. Własność mechanizmów sterowania pozostaje w Research Autopilot. Wydanie, Pages i dostęp do danych wrażliwych mają osobne bramki.

Zależności między etapami: V1 → V2 → V3 → V4. Przegląd PR i wyniki CI nie oznaczają wdrożenia modelu. Status docelowo aktualizowany na podstawie testów i SHA.

## Najbliższe pakiety prac

**Wersja planu:** 1.0.0 · **Data:** 2026-12-03 · **Priorytet:** P2 (uruchomić po potwierdzeniu odbiorcy lub środowiska)
**Szacunek:** 3–4 po wyborze odbiorcy PR do odbioru zaplanowanego zakresu. To liczba pakietów pracy, nie procent gotowości ani gwarancja wydania.

### Punkt wyjścia

Kontrakty i architektura są opisane, lecz nie ma wykonywalnego API ani dostawcy.

Wersja źródłowa zapisana w metadanych: `0.1.0`.

Źródła: [main 46054b67bd](https://github.com/MatPomGit/lib-vlm/commit/46054b67bdce8325b705791020bb319d358491c8) · [README](https://github.com/MatPomGit/lib-vlm/blob/46054b67bdce8325b705791020bb319d358491c8/README.md) · [PROJECT_STATE.yaml](https://github.com/MatPomGit/lib-vlm/blob/46054b67bdce8325b705791020bb319d358491c8/PROJECT_STATE.yaml).

### Kolejność realizacji

1. **Pierwsze zadanie.** Uzgodnić jeden przypadek lokalnego wnioskowania tekstowego. Zaimplementować minimalne typy żądań, odpowiedzi, capabilities i błędów; testy uruchamiać bez modelu.
2. **Weryfikacja.** Dodać jeden lokalny adapter z kontrolą rozmiaru i czasu odpowiedzi. Porównać test z atrapą i test na jednym modelu, na syntetycznej treści.
3. **Odbiór i dalszy zakres.** Obraz dopiero po przyjęciu tekstowego przepływu u konsumenta, audio tylko na zamówienie. Bez osobnej orkiestracji, automatycznego routingu i wysyłania danych poza środowisko.

### Kryterium zamknięcia

Pakiet albo minimalny przepływ offline zweryfikowany poza checkoutem, udokumentowane testy na docelowym SHA i jeden opisany przypadek użycia. Walidacja urządzenia wyłącznie tam, gdzie jest wymagana przez zakres. Stabilne wydanie wymaga dodatkowo niezależnej recenzji, licencji, zgodności kontraktu, autoryzacji oraz testu instalacji wydanego artefaktu.
