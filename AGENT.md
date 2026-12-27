# Proces de lucru si colaborare cu AI

## 1. Abordare
Am folosit un asistent AI pentru ghidare pas cu pas, generarea structurii in Python si depanarea erorilor locale. Deciziile (pastrarea Python, structura CLI, impartirea in 2 iteratii) si verificarile au fost facute de mine.

## 2. Etapele si tipul de cereri (prompturi)
- **Setup & Git:** instalare Git, clonare repo, rezolvare eroare `user.name`/`user.email` si autentificare prin Personal Access Token (dupa eroarea de redirect local `127.0.0.1`).
- **Iteratia 1 (`e2c9ad7`):** crearea structurii `src/` si `tests/` pentru conversii intre baze (2-36), fractii si afisarea pasilor (`--trace`).
- **Iteratia 2 (`86d2cc9`):** adaugarea aritmeticii in baza B (`src/arithmetic.py`), modul `--demo`, teste unitare (`unittest`) si `README.md`.
- **Verificare locala:** instalarea Python, rularea testelor (`4/4 OK`) si verificarea comenzilor `--demo` si `--trace`.

## 3. Ce am invatat / Limitari
- Aplicatia este un CLI determinist construit cu ajutorul AI (nu contine un agent autonom la runtime).
- Conversiile fractionare folosesc virgula mobila, deci pot avea limite de precizie.
