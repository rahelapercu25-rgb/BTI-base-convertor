# BTI-base-convertor

Aplicatie CLI in Python (fara librarii externe) pentru conversii si aritmetica in bazele 2-36.

## Iteratii
- Iteratia 1: conversii intre baze (inclusiv fractii) si pasi intermediari (`--trace`).
- Iteratia 2: adunare si scadere in baza B (`--add`, `--sub`), mod `--demo`, teste unitare.

## Rulare
```bash
python -m src.cli --demo
python -m unittest discover -s tests -v

