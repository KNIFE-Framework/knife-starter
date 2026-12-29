# KNIFE Starter

<!-- setup:start -->
> [!WARNING]
> **Repozitár ešte nebol prispôsobený pre nového používateľa.** Jednorazový krok po klone:
>
> ```
> python knife.py setup
> ```
>
> Na macOS a Linuxe `python3`. V Claude Code stačí napísať `/setup`. Tento oznam potom zmizne.
<!-- setup:end -->

**Prvýkrát tu? [Začni tu](content/docs/sk/zacni-tu/index.md).**

Zbierka KNIFE s jadrom na jej budovanie. Vo vývoji.

**Pomáha ti AI:** treba nainštalovaný [Claude Code](https://code.claude.com/docs/en/setup) s plateným alebo Console účtom. Ostatné funguje aj bez neho.

- `content/docs/<jazyk>/` obsah
- `core/` šablóny a skripty
- `config/` nastavenia
- `publishing/docusaurus/` web
- `.claude/` príkaz `/knife` a skilly tútora
- `student/` tvoj progres z kurzov (vznikne sám, Git ho ignoruje)

## Príkazy

```
python knife.py new knife "Názov"    # aj course, sdlc, 7ds, q12
python knife.py dev                  # živý náhľad
python knife.py build                # zostavenie webu
python knife.py check                # kontrola záznamov
python knife.py diary                # denník zo správ commitov
```

Vo VS Code netreba terminál: **Terminal → Run Task** a vyber úlohu `KNIFE: …`.

Na macOS a Linuxe `python3`. Treba Python, Node (verzia v `.nvmrc`) a Git.

## Autor

Autor platformy KNIFE je Roman Kazička. Autorom tvojich záznamov si ty: meno sa vezme z `git config user.name`. Iné meno nastavíš v `config/global.yml`.

## Licencia

Kód je pod [MIT](LICENSE), obsah dodaný s platformou pod [CC BY 4.0](LICENSE-DOCS). Výnimkou je kurz, ktorý má vlastný súbor `LICENCIA.txt`: platia preň jeho podmienky. Môžeš ho kopírovať, upravovať aj predávať, ak uvedieš autora, odkaz na licenciu a či si niečo zmenil(a). Napríklad:

> Založené na KNIFE Starter, autor Roman Kazička, https://github.com/KNIFE-Framework/knife-starter, licencia CC BY 4.0, upravené.

Tvoje vlastné záznamy sú tvoje. Licenciu im vyberieš pri `setup`.

## Kurzy

Táto verzia neobsahuje žiadny kurz, len mechanizmus na jeho vedenie (`/course`, `/quiz`, `/progress`, `/exam`). Pozri [Kurzy](content/docs/sk/courses/index.md).

Skilly z cudzieho repozitára si pred použitím prečítaj (`.claude/skills/`).
