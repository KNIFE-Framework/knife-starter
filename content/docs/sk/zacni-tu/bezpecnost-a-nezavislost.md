---
title: "Bezpečnosť a nezávislosť"
---

# Bezpečnosť a nezávislosť

**Prečítaj si to skôr, než AI zveríš svoj obsah.** Platí to pre Claude aj pre každý iný nástroj s AI.

## Čo AI vidí

Čo AI potrebuje prečítať, aby ti pomohla, sa posiela na servery jej prevádzkovateľa. Aj keď súbory ležia u teba.

- Nedávaj jej heslá, tokeny, platobné údaje ani osobné údaje iných ľudí.
- Cudzie alebo dôverné dokumenty (zmluvy, údaje zákazníkov, pacientov) len so súhlasom a podľa pravidiel tvojej organizácie.
- Otváraj jej len priečinok, v ktorom má pracovať.
- Povoľovací režim nechaj taký, že sa pred krokom spýta.
- Nepripájaj telefón ani web k počítaču, kým nevieš, prečo to robíš. Pripojený rozhovor smie používať súbory a aplikácie na tvojom počítači.

## Učí sa AI na tvojom obsahu?

Pre Claude, podľa [dokumentácie o údajoch](https://code.claude.com/docs/en/data-usage) (stav 29. 12. 2026):

| Účet | Trénovanie modelov | Ako dlho sa údaje uchovávajú |
|---|---|---|
| Free, Pro, Max, keď je voľba **zapnutá** | áno | 5 rokov |
| Free, Pro, Max, keď je voľba **vypnutá** | nie | 30 dní |
| Team, Enterprise, API | predvolene nie | štandardne 30 dní |

**Skontroluj si to hneď:** https://claude.ai/settings/data-privacy-controls

Ak pošleš spätnú väzbu cez `/feedback`, odošle sa aj rozhovor a uchováva sa 5 rokov.

Pravidlá sa menia a iné nástroje majú vlastné. Over si ich pred začiatkom a potom občas znova.

## Zdieľanie

| Čo | Kto to môže vidieť |
|---|---|
| Súkromný repozitár | ty a ľudia, ktorých pridáš |
| Verejný repozitár alebo zverejnený web | ktokoľvek |
| Zdieľaný rozhovor alebo odkaz | ten, komu odkaz dáš, a komu ho pošle ďalej |

Čo raz zverejníš, môže niekto skopírovať. Čo raz uložíš do Gitu, ostáva v histórii.

## Nestaň sa dobrovoľným rukojemníkom

Ak opakovaný proces, ktorý má vždy dopadnúť rovnako (napríklad faktúra, záloha, zostavenie webu), pri každom behu rieši AI agent, závisíš od toho, či jeho server beží, koľko stojí a či sa správa rovnako ako včera. **Keď ho niekto vypne, proces zastane.**

Odporúčanie: **AI použi na to, aby proces pomohla postaviť. Spúšťaj ho ako obyčajný program na vlastných zdrojoch,** ktorý dá pri rovnakom vstupe rovnaký výsledok.

| | AI rieši proces pri každom behu | AI napíše program, ty ho spúšťaš |
|---|---|---|
| Keď AI nie je dostupná | proces stojí | proces beží |
| Výsledok | môže sa líšiť | rovnaký pri rovnakom vstupe |
| Cena | pri každom behu | hlavne pri vytvorení a úpravách |
| Kontrola | ťažšia | program si vieš prečítať a otestovať |

**Takto je postavený aj tento štartér.** Nový záznam, kontrola a zostavenie webu sú obyčajný program `knife.py`, ktorý funguje bez AI. AI ti s ním pomáha a učí ťa. Tvoj obsah sú obyčajné textové súbory, ktoré máš u seba aj s históriou, takže ich otvoríš aj bez AI a bez GitHubu.
