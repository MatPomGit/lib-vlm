# lib-vlm

**Wersja źródła:** 1.0.0. Minimalny adapter tekstu i obrazu do wcześniej uruchomionego, izolowanego lokalnego Ollama. Przeznaczony wyłącznie do jawnie oznaczonych danych syntetycznych. Testy używają zaślepki protokołu, nie modelu.

Python 3.11 lub nowszy. Brak zależności wykonawczych pakietu. Zainstaluj lokalnie: `python -m pip install .`.

```python
from lib_vlm import LocalOllama, ModelRequest

request = ModelRequest("case1", "local-model:latest", "Return the name of a shape.")
print(LocalOllama().infer(request, synthetic_only=True).text)
```

Podaj dokładny identyfikator już zainstalowanego modelu. Adapter nie pobiera modeli. Użyj backendu z wyłączonymi połączeniami zewnętrznymi. Pakiet nie może poświadczyć izolacji serwera. Testy offline bez serwera: `python -m unittest discover -s tests -v`.

[Kontrakt MVP](docs/contracts.md) · [Prywatność](docs/privacy.md) · [Plan rozwoju](docs/roadmap.md) · [Licencja Apache-2.0](LICENSE).
