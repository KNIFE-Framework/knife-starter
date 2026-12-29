---
name: done
description: Tick off a step in your worksheet, attach a note or screenshot and save it to the diary
argument-hint: "<step number> [note]"
---

**Jazyk rozhovoru:** `language` v `config/global.yml`; ak je prázdny, jazyk, ktorým píše používateľ. Obsah zo súborov v inom jazyku prelož.

Krok a poznámka: `$ARGUMENTS`. Hárok je `content/docs/sk/zacni-tu/moj-harok.md`.

1. Bez čísla ukáž kroky s fajkami a spýtaj sa, ktorý je hotový.
2. Zmeň `- [ ]` na `- [x]` pri danom kroku.
3. Poznámku používateľa zapíš pod „Poznámky a snímky“ ako `### Krok N (dátum)`, jeho slovami. Nič nedomýšľaj.
4. Ak priložil snímku ako súbor, pozri si ju. Ak na nej vidíš heslo, token, platobné údaje alebo cudzie osobné údaje, neukladaj ju a povedz prečo. Inak ju skopíruj do `img/` vedľa hárku ako `krok-N.png` a vlož `![popis](./img/krok-N.png)`.
5. Toto volanie je požiadavka na commit: pridaj len hárok a jeho obrázky a commitni so správou `✅ Krok N: názov kroku`.
6. Povedz, čo je ďalší krok. Push urob, len ak o to požiada.
