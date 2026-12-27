# BTI-base-convertor

## Obiectiv
Aplicatie CLI in Python (fara librarii externe) pentru exemplificarea conversiilor si a operatiilor aritmetice intre bazele de numeratie 2-36, inclusiv fractii si pasi intermediari, dezvoltata incremental cu asistenta AI pentru seminarul BTI.

## Functionalitati
- Conversii intre bazele 2-36 (inclusiv parte fractionara) cu afisarea pasilor (`--trace`).
- Adunare si scadere in baza B (`--add`, `--sub`) cu gestionarea semnelor si a transportului/imprumutului.
- Mod demonstrativ (`--demo`) si teste unitare (`unittest`).

## Iteratii
- Iteratia 1: conversii intre baze (inclusiv fractii) si pasi intermediari (`--trace`).
- Iteratia 2: adunare si scadere in baza B (`--add`, `--sub`), mod `--demo`, teste unitare.

## Rulare
```bash
python -m src.cli --demo
python -m unittest discover -s tests -v
