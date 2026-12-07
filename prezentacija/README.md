# Pregled različitih Linux distribucija

Generator prezentacije za seminarske radove.

## Struktura

* `content/slides.json` — sav tekst, metapodaci i uporedna tabela
* `src/theme.py` — font, boje i dimenzije slajda (16:9)
* `src/helpers.py` — učitavanje JSON-a, formatiranje teksta i podnožje
* `src/layouts.py` — naslovni slajd, slajd sa stavkama i tabela
* `src/main.py` — sklapanje i snimanje `.pptx` fajla

## Pokretanje (Windows / Python 3.13)

```powershell
py -3.13 -m pip install -r requirements.txt
py -3.13 -m src.main
```

Izlazni fajl se snima kao `pregled\_linux\_distribucija.pptx` u korenu projekta.

## 

