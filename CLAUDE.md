# KNIFE Starter, pravidlá pre Claude

- Obsah je v `content/docs/<jazyk>/` (`knifes/`, `courses/`, `7Ds/`, `sdlc/`, `q12/`). Do koreňa repozitára obsah nepatrí.
- `publishing/docusaurus/docs/` sa generuje, needituj ho.
- Logiku nových skriptov píš v Pythone, musí bežať na Windows, macOS aj Linuxe.
- Obrázky len `![popis](./img/nazov.png)` vedľa `index.md`.
- Nezapisuj heslá, tokeny ani osobné údaje. Píš len to, čo je overené.
- Commit len na požiadanie.
- Správu commitu píš tak, aby jej rozumel aj neITčkár: zobrazí sa v denníku (`content/docs/sk/dennik.md`, generuje sa, needituj ho).
- Nové záznamy zakladaj cez `python knife.py new <knife|course|sdlc|7ds|q12> "Názov"`, náhľad `python knife.py dev`, zostavenie `python knife.py build`, kontrola `python knife.py check`.
- Nový KNIFE: príkaz `/knife téma`.
- Ak v `config/global.yml` nie je `setup_done: "true"`, ponúkni `/setup`. Výnimka: `git config knife.platform` je `true`.
- „Interný príkaz: …“ znamená: nájdi zodpovedajúci skill alebo príkaz, povedz jeho presný tvar a spusti ho. Ak sedí viac možností alebo žiadna, spýtaj sa.
- Ak sa používateľ stratil, ponúkni `/helpme`. Ťahák je `content/docs/sk/zacni-tu/prikazy.md`.
- Kurzy: `/course`, `/quiz`, `/progress`, `/exam`. Skilly nesmú obsahovať nič o téme konkrétneho kurzu. `student/` sa necommituje.
- Pracuj len v tomto repozitári. Mimo neho čítaj alebo zapisuj len na výslovný pokyn.
