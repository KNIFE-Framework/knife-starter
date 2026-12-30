---
title: "Začni tu"
---

# Začni tu

KNIFE Starter je tvoje vlastné miesto na zapisovanie toho, čo vieš, s históriou a vlastným webom. Technické veci urobí AI. Ty sa prihlasuješ, čítaš a potvrdzuješ.

Platí to pre Windows, Mac aj Linux. Kde sa líšia, je to napísané.

**Štartér na GitHube:** https://github.com/KNIFE-Framework/knife-starter . Nemusíš z neho nič sťahovať, svoju kópiu ti v kroku 4 pripraví Claude.

**Stratil(a) si sa? Napíš Claude `/helpme`.** Všetko, čo sa dá napísať, je v [ťaháku](./prikazy.md).

> **Zadarmo:** šablóna, tento návod, tvoj prvý záznam a web (kroky 1 až 6). **Platené:** kurz s AI tútorom a webinár, začínajú krokom 7. Plán Claude Pro platíš firme Anthropic. [Pozri príbeh a ponuku](./ponuka.md).

## O čom to celé je

Vyriešil(a) si niečo a o tri mesiace to riešiš znova, lebo si nepamätáš ako? Tu si to zapíšeš tak, že to nájdeš a môžeš ukázať.

Naučíš sa **cestovať v čase** a mať **dielňu vždy pripravenú a upratanú**.

- **Cestovať v čase:** každé uloženie do Gitu (commit) je zastávka s dátumom a popisom. Vidíš, čo a kedy pribudlo, a vieš sa k tomu vrátiť. Platí to len pre to, čo je uložené.
- **Upratanú dielňu:** prácu skončíš uložením. Nabudúce nehľadáš, kde si prestal(a), hneď pokračuješ.

Pomôžu ti dva zápisníky:

| Zápisník | Načo je | Kde je |
|---|---|---|
| **Surový zápisník** | všetko, ako to príde: snímky, chyby, nápady | u teba, napríklad v OneNote |
| [**Môj hárok**](./moj-harok.md) | kde si na ceste: fajky za hotové kroky, každá potvrdená commitom s dátumom | v tvojom projekte |

Claude sa dá otvoriť vo viacerých oknách. Čo v ktorom uvidíš, a ako spolu nástroje fungujú, ukazuje obrázok [Ako spolupracujú nástroje s AI](./ako-spolupracuju-nastroje.md).

---

## Skôr než sa rozhodneš: čo budeš potrebovať

![Na počítači bude aplikácia Claude, programy Git, GitHub CLI, Python a Node.js a priečinok s projektom. Potrebuješ účet Claude s plánom Pro alebo vyšším a účet GitHub Free. Vlastná doména, cloudové úložisko a poznámkový blok sú výhodou](./img/potrebne.png)

### Programy

| Program | Načo je | Kto a kedy ho inštaluje |
|---|---|---|
| Aplikácia Claude | rozprávaš sa s AI, ktorá robí technické veci | ty, v kroku 2 |
| Git | ukladá históriu zmien | Claude, v kroku 4 |
| GitHub CLI (`gh`) | prihlásenie na GitHub | Claude, v kroku 4 |
| Python 3 | spúšťa skripty projektu | Claude, v kroku 4 |
| Node.js 22 | zostaví tvoj web | Claude, v kroku 4 |

Čo už máš, sa neinštaluje znova.

### Práva na počítači

**Počítaj s tým, že budeš potrebovať práva správcu (admin):** pri inštalácii si systém môže vypýtať jeho heslo. Windows skupina „Power Users“ tieto práva nedáva.

Na firemnom alebo školskom počítači sa **ešte pred začatím** opýtaj správcu, či smieš programy zo zoznamu inštalovať a či tvoja organizácia povoľuje AI nástroje. Môžeš mu poslať tabuľku vyššie.

### Ostatné

| Čo | Podrobnosti |
|---|---|
| Účty | GitHub (zadarmo) a Claude s plateným plánom (krok 1) |
| Systém | Windows 10 alebo novší, macOS 13 alebo novší, Linux podľa poznámky v kroku 2 |
| Pamäť | aspoň 4 GB RAM |
| Miesto na disku | len balíky pre web zaberú asi 650 MB, k tomu programy |

### Chceš do toho ísť?

Dostaneš vlastné miesto na poznámky s históriou a webom. Za to nainštaluješ programy zo zoznamu, budeš platiť Claude a pustíš AI na svoj počítač a GitHub. Čo to znamená, je v nasledujúcej časti.

## Skôr než začneš: bezpečnosť

Prečítaj si [Bezpečnosť a nezávislosť](./bezpecnost-a-nezavislost.md): čo AI vidí, či sa učí na tvojom obsahu a prečo sa od nej nestať závislým. Trvá to pár minút.

## Skôr než začneš: zápisník

Priprav si **jeden dokument**, do ktorého budeš počas celej cesty lepiť snímky obrazovky a písať poznámky. Ulož ho do Dokumentov pod názvom `KNIFE zápisník` (nie do priečinka `moj-knife`, ten musí ostať prázdny).

**Ak už niečo na poznámky používaš, ostaň pri tom.** Ak nie, vezmi OneNote.

| Nástroj | Kedy |
|---|---|
| [OneNote](https://www.onenote.com/) | predvoľba: zadarmo aj bez Microsoft 365, stačí účet Microsoft (bezplatných 5 GB na poznámky a snímky stačí); Windows, Mac aj web |
| [Google Dokumenty](https://docs.google.com/) | náhrada, aj pre Linux: nič sa neinštaluje |
| Word alebo [LibreOffice](https://www.libreoffice.org/download/) Writer | ak ho už máš alebo nechceš ďalší účet |

Ako dostať snímku do dokumentu:

| Systém | Odfoť časť obrazovky | Vlož |
|---|---|---|
| Windows | `Win+Shift+S` | `Ctrl+V` |
| Mac | `Cmd+Ctrl+Shift+4` | `Cmd+V` |
| Linux | `PrtSc`, zvoľ kopírovanie | `Ctrl+V` |

Ku každej snímke napíš číslo kroku a jednu vetu: čo si čakal(a) a čo sa stalo.

## 1. Dva účty

- **GitHub** (zadarmo): https://github.com/signup
- **Claude** s plánom Pro, Max, Team alebo Enterprise: https://claude.ai . Bezplatný plán nestačí.

### Účet na GitHube krok za krokom

| # | Čo urobíš | Na čo si dať pozor |
|---|---|---|
| 1 | Otvor https://github.com/signup | Ak už účet máš, stačí sa prihlásiť. |
| 2 | Zadaj e-mail, heslo a používateľské meno | E-mail, ku ktorému sa dostaneš. Meno je verejné. Heslo nové, ulož si ho do správcu hesiel alebo do prehliadača. |
| 3 | Over e-mail podľa správy od GitHubu | Ak nepríde, pozri do spamu. Bez overenia si nevytvoríš repozitár. |
| 4 | Vyber bezplatný plán (Free), ak sa opýta | Na tento návod stačí. |

**Dvojfaktorové overenie (2FA)** na začiatku zapínať nemusíš. GitHub ho vyžaduje od časti používateľov a dá im na zapnutie 45 dní. Keď sa v nástrojoch zorientuješ, zapni si ho, chráni účet aj po úniku hesla.

## 2. Aplikácia Claude

Nainštaluj aplikáciu Claude a prihlás sa. Postup a odkazy na stiahnutie: https://code.claude.com/docs/en/desktop-quickstart

| Systém | Poznámka |
|---|---|
| Windows | bežný inštalátor |
| Mac | bežný inštalátor |
| Linux | len Ubuntu 22.04+ alebo Debian 12+, verzia beta. Iné distribúcie používajú Claude Code v termináli. |

### Druhá možnosť: Claude vo VS Code

Pre začiatočníka je jednoduchšia aplikácia Claude. Ak už používaš VS Code, môžeš namiesto nej použiť rozšírenie:

| # | Čo urobíš |
|---|---|
| 1 | Vo VS Code otvor **Extensions** (Windows a Linux `Ctrl+Shift+X`, Mac `Cmd+Shift+X`). |
| 2 | Vyhľadaj **Claude Code** od Anthropic a daj **Install**. |
| 3 | Cez **File → Open Folder** otvor prázdny priečinok `moj-knife` (pozri krok 3). |
| 4 | Klikni na ikonu Claude a prihlás sa v prehliadači. |
| 5 | Pokračuj krokom 4: skopíruj a odošli správu pre Claude. |

Viac: https://code.claude.com/docs/en/vs-code

## 3. Priečinok

1. Vytvor prázdny priečinok `moj-knife`, napríklad v Dokumentoch.
2. Otvor **aplikáciu Claude** (tú, ktorú máš z kroku 2) a hore vľavo prepni na **`</>`** (Code).

   ![Ľavý horný roh aplikácie Claude, v červenom rámiku je zapnutý prepínač Code, vedľa neho ikona bublín pre chat](./img/claude-code-prepinac.png)

3. Pod políčkom na písanie nechaj **Local** a vľavo od neho vyber priečinok `moj-knife`. Kým nie je vybraný, stojí tam napríklad **Start from scratch**.

   ![Políčko na písanie v aplikácii Claude, pod ním v červených rámikoch výber priečinka Start from scratch a voľba Local](./img/claude-code-priecinok.png)

4. Povoľovací režim nechaj na **Manual**: Claude sa pred každým krokom spýta.

> **Začni na Local a ostaň na ňom.** Iné voľby teraz nepotrebuješ. Čo je Cloud a kedy sa hodí, vysvetľuje [Local a Cloud](./local-a-cloud.md).

V režime chatu (ikona bublín) Claude s tvojím priečinkom takto nepracuje. Ak používaš VS Code, tento krok máš v časti vyššie.

## 4. Jedna správa pre Claude

Skopíruj a odošli:

```
Priprav mi v tomto priečinku KNIFE Starter. Nie som technický človek, vysvetľuj jednoducho, po slovensky, a pred každým krokom povedz, čo spraví.
1. Zisti, aký mám systém a či mám Git, Python 3, Node.js 22 a GitHub CLI. Čo chýba, nainštaluj z oficiálnych zdrojov.
2. Pomôž mi prihlásiť sa do GitHubu cez prehliadač, nastav Git, aby toto prihlásenie používal (gh auth setup-git), a nastav meno a e-mail pre Git.
3. Vytvor mi súkromný repozitár moj-knife zo šablóny KNIFE-Framework/knife-starter a nechaj len hlavnú vetvu.
4. Naklonuj ho priamo do tohto priečinka.
5. Over, že origin smeruje na môj repozitár a že doň vieš posielať zmeny (git push --dry-run), a povedz mi, čo mám urobiť ďalej. Heslá odo mňa nepýtaj do chatu.
```

Počas toho sa môže otvoriť prehliadač (prihlásenie do GitHubu) alebo okno systému s otázkou na heslo pri inštalácii. To vypĺňaš ty, nikdy nie do chatu.

### Ako sa Claude dostane do tvojho repozitára

Claude nedostane tvoje heslo. Prihlásiš sa raz v prehliadači, prihlásenie ostane uložené na tvojom počítači a Claude ho používa, keď posiela zmeny na GitHub. Žiadny token ani súbor `.env` na to nepotrebuješ.

Hotovo je vtedy, keď Claude potvrdí dve veci:

- projekt je prepojený s **tvojím** repozitárom `tvoje-meno/moj-knife`, nie so šablónou,
- skúšobné odoslanie prešlo.

Ak niečo z toho neplatí, napíš: „Skontroluj prihlásenie do GitHubu a prepojenie s mojím repozitárom.“ Podrobnosti sú v článku [Ako sa Claude dostane na GitHub](./pristup-na-github.md).

## 5. Prvý záznam

Keď Claude povie, že je hotovo, **začni v tom istom priečinku novú konverzáciu** a píš:

| Príkaz | Čo urobí |
|---|---|
| `/setup` | raz na začiatku: tvoje meno, názov webu, licencia |
| `/knife téma` | pomôže ti napísať prvý záznam |

Ak k štartéru dostaneš kurz, spustíš ho cez `/course` ([Kurzy](../courses/index.md)).

## 6. Tvoj web a uloženie práce

Napíš Claude vlastnými slovami:

- „Ukáž mi môj web.“
- „Ulož moju prácu na GitHub.“

Tvoj progres z kurzu ostáva len na tvojom počítači.

## 7. Pokračovanie: platený kurz

**Tu sa končí bezplatná časť.** Príbeh, obsah a prihlásenie sú na stránke [Platený kurz a webinár](./ponuka.md).

Po krokoch 1 až 6 máš pripravené prostredie, prvý záznam a svoj web. To je základ a zároveň príprava na kurz.

**Kurz KNIFES Fundamentals** (platený, prihlasovanie pripravujeme):

| Časť | Čo sa naučíš | Čo vytvoríš |
|---|---|---|
| Lekcia 1: Prečo KNIFE | na čo KNIFE slúži | vetu o probléme, ktorý riešiš |
| Lekcia 2: Štruktúra | z akých častí sa záznam skladá | rozbor jedného KNIFE |
| Lekcia 3: Vlastný KNIFE | ako napísať dokument s overiteľným príkladom | rozpracovaný vlastný KNIFE |
| Praktická úloha | overiť si, že tvoj návod funguje | hotový KNIFE |

Kurz vedie AI tútor, po lekciách sú krátke kvízy. Budeš pokračovať vo svojom projekte `moj-knife`, nezačínaš odznova.

---

## Keď sa zasekneš

Sprav snímku obrazovky a napíš, pri ktorom kroku si a čo si čakal(a). Ak už Claude funguje, opýtaj sa najprv jeho.
