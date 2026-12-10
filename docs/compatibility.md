# Zgodność i możliwości

Wersje poniżej opisują **planowane cele**, nie wyniki wykonanych testów.

| Warstwa | Zakres | Status |
| --- | --- | --- |
| Python | 3.11+ (proponowany) | NOT_RUN |
| Ollama API | lokalny model tekstowy i VLM | NOT_RUN |
| llama.cpp server | obsługiwane przez konkretny model modalności | NOT_RUN |
| API kompatybilne z OpenAI | zgodny podzbiór endpointów | NOT_RUN |
| Windows / Linux | docelowe środowiska klienta | NOT_RUN |
| Wideo / audio native | zależne od modelu i backendu | NOT_RUN |

Zdolności modelu (`vision`, `audio`, `structured_output`, `tool_calling`, `streaming`) nie mogą być domniemane na podstawie nazwy dostawcy. Konkretne wyniki testów i identyfikatory modeli należy dopisywać dopiero po ich uruchomieniu.

## MVP 1.0.0

Pakiet wymaga Python 3.11+. MVP używa endpointu Ollama /api/chat bez streamingu. Ścieżka dostawcy jest lokalna; realna inferencja pozostaje NOT_RUN.
