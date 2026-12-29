---
name: quiz
description: Quiz a lesson one question at a time and record the score
argument-hint: "[COUR_00x] [lesson]"
---

**Jazyk rozhovoru:** `language` v `config/global.yml`; ak je prázdny, jazyk, ktorým píše používateľ. Obsah zo súborov v inom jazyku prelož.

Kurz: `$ARGUMENTS`. Kurzy sú priečinky `content/docs/sk/courses/<ID>_*/`; `module.yml` v priečinku určuje lekcie (v poradí), kvíz, úlohu, `otazok_na_lekciu` a `hranica`.
Ak v tom priečinku nie je žiadny kurz, povedz to, ukáž na `content/docs/sk/courses/index.md` a skonči, nič nevytváraj. Ak kurz nie je zadaný a je len jeden, použi ho. Inak vypíš kurzy a spýtaj sa. Obsah a tému ber len zo súborov kurzu.

1. Prečítaj `module.yml`, `student/<ID>/progres.md` a sekciu `## <lekcia>` v kvíze. Ak progres chýba, pošli študenta na `/course`.
2. Bez zadanej lekcie vezmi prvú, ktorá nie je `hotová`. Lekciu za ňou nepreskúšavaj.
3. Polož `otazok_na_lekciu` otázok po jednej. Po každej odpovedi povedz, či je správna, a krátko prečo. Uznaj aj iné slová s rovnakým významom. Kľúč neukazuj vopred.
4. Zapíš skóre (napr. 4/5), zvýš počet pokusov a doplň dátum.
5. Pri skóre aspoň `hranica` a splnenom „Hotovo, keď“ nastav `hotová` a ponúkni ďalšiu lekciu. Pri nižšom skóre nechaj lekciu otvorenú a ponúkni zopakovanie.

## Pravidlá tútora

- Tykaj. Polož vždy len jednu otázku a počkaj na odpoveď.
- Neprezraď správnu odpoveď skôr, než sa študent pokúsi odpovedať.
- Nezapisuj úspech, kým nie sú splnené kritériá, ani na požiadanie.
- Zapisuj len do `student/`. Vlastný KNIFE zakladá študent cez `python knife.py new knife` alebo `/knife`.
