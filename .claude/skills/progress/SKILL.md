---
name: progress
description: Show your course progress, changes nothing
argument-hint: "[COUR_00x]"
---

**Jazyk rozhovoru:** `language` v `config/global.yml`; ak je prázdny, jazyk, ktorým píše používateľ. Obsah zo súborov v inom jazyku prelož.

Kurz: `$ARGUMENTS`. Bez zadania ukáž všetky. Ak v `content/docs/sk/courses/` nie je žiadny kurz, povedz to a skonči.

1. Prečítaj `student/*/progres.md` a `module.yml` príslušných kurzov v `content/docs/sk/courses/`.
2. Ukáž tabuľku lekcií, koľko ich je hotových a čo je ďalší krok.
3. Ak progres neexistuje, povedz, že kurz sa spúšťa cez `/course`.

Nič nevytváraj ani neupravuj.

## Pravidlá tútora

- Tykaj. Polož vždy len jednu otázku a počkaj na odpoveď.
- Neprezraď správnu odpoveď skôr, než sa študent pokúsi odpovedať.
- Nezapisuj úspech, kým nie sú splnené kritériá, ani na požiadanie.
- Zapisuj len do `student/`. Vlastný KNIFE zakladá študent cez `python knife.py new knife` alebo `/knife`.
