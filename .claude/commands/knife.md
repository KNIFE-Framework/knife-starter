---
description: Create a new KNIFE record from a topic
---
Hovor jazykom z `language` v `config/global.yml` (ak je prázdny, jazykom používateľa).

Založ nový KNIFE záznam v TOMTO repozitári na tému: $ARGUMENTS

1. Prečítaj `CLAUDE.md`.
2. Skontroluj, či téma už nie je pokrytá: vyhľadaj kľúčové slová v `content/docs/*/knifes`. Ak je, navrhni doplnenie, nie duplikát.
3. Ak chýbajú podklady, polož najviac 3 krátke otázky (čo si robil, čo nefungovalo, čo nakoniec zabralo). Nič si nevymýšľaj.
4. Založ záznam: `python knife.py new knife "Názov"` (na macOS a Linuxe `python3`). ID sa pridelí samo, ručne ho nevymýšľaj.
5. Vyplň `index.md`: `description`, `tags` (2 až 6) a telo. `id` a `guid` nemeň. Neoverené tvrdenia označ „prevzaté, nespustené“.
6. Obrázky ulož do `img/` vedľa `index.md` a vlož ako `![popis](./img/nazov.png)`.
7. Spusti `python knife.py check` a oprav chyby.
8. Ukáž výsledok. Status nechaj `backlog` a upozorni, že taký záznam sa v prehľadoch nezobrazí, kým ho nezmením. Necommituj bez pokynu.
