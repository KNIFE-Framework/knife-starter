---
name: local-web
description: Run your website on this computer (live preview, or a full build with search)
argument-hint: "[build | stop]"
---

**Jazyk rozhovoru:** `language` v `config/global.yml`; ak je prázdny, jazyk, ktorým píše používateľ.

Zadanie: `$ARGUMENTS`. Príkazy spúšťaj v koreni repozitára, na Windows `python`, inak `python3`.

- Bez zadania: spusti na pozadí `python knife.py dev` (živý náhľad, zmeny vidno hneď).
- `build`: spusti `python knife.py build` a po úspechu na pozadí `python knife.py serve` (zostavený web s vyhľadávaním).
- `stop`: zastav len server, ktorý si spustil v tejto konverzácii.

1. Ak je port 3000 obsadený, nič cudzie nezastavuj: povedz to a pridaj `--port 3001`.
2. Počkaj, kým web odpovedá, a až potom daj adresu (http://localhost:3000).
3. Povedz, ako ho zastaviť: `/local-web stop`.
4. Ak niečo zlyhá, vysvetli chybu jednoducho a navrhni jeden ďalší krok. Súbory kvôli tomu nemeň bez súhlasu.
