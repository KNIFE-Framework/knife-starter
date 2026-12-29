---
title: "Čo napísať Claude"
---

# Čo napísať Claude

**Stratil(a) si sa? Napíš `/helpme`.** Povie ti, kde si a čo je ďalší krok.

S Claude sa hovorí obyčajnou rečou. Príkazy s lomkou robia vždy to isté, voľne povedané vety si Claude môže vyložiť rôzne. Čím presnejšie to povieš, tým skôr dostaneš, čo čakáš.

Ak si nepamätáš presný tvar, povedz „interný príkaz“ a opíš ho, napríklad: **„interný príkaz: lokálny web s buildom“**.

## Zoznam príkazov priamo v aplikácii

Príkazy si nemusíš pamätať. Toto sú snímky z aplikácie Claude, karta Code.

**1. Do políčka napíš `/`.** Otvorí sa ponuka. Keď píšeš ďalej, zoznam sa zužuje. Všetko nájdeš pod **All skills** a **All commands**.

![Po napísaní lomky sa nad políčkom otvorí ponuka so skillmi, modelom, povoľovacím režimom a prostredím Local](./img/claude-code-zoznam-prikazov.png)

**2. Vyber príkaz a pozri na sivú nápovedu.** Ukazuje, čo môžeš dopísať. Hranaté zátvorky znamenajú, že to dopísať nemusíš, znak `|` znamená „alebo“.

![V políčku je príkaz local-web a za ním sivá nápoveda build alebo stop](./img/claude-code-napoveda-prikazu.png)

| Nápoveda | Čo napíšeš |
|---|---|
| `[build \| stop]` | `/local-web`, `/local-web build` alebo `/local-web stop` |
| `<step number> [note]` | číslo kroku musí byť, poznámka nemusí: `/done 4 hotovo` |

V tej istej ponuke vidíš aj **Environment** (nechaj **Local**) a **Permission mode**, čiže povoľovací režim. Na začiatku ho nastav na **Manual**.

V zozname môžu byť aj ďalšie položky, ktoré s týmto projektom nesúvisia.

## Pravý panel aplikácie

Ukazuje, **v čom Claude práve pracuje a k čomu má prístup**. Otvoríš ho ikonou zoznamu vpravo hore.

![Pravý panel aplikácie Claude: prostredie Local, priečinok, vetva, pokyny, pamäť, ovládanie na diaľku, pripojené služby a zmeny s tlačidlom Create PR](./img/claude-code-pravy-panel.png)

| Časť | Čo znamená |
|---|---|
| **Local** | práca beží na tvojom počítači |
| **priečinok** (na obrázku `knife-starter`) | v ňom Claude pracuje |
| **vetva** (na obrázku `starter-v2`) | verzia projektu v Gite, na ktorej si |
| **Instructions** | pokyny pre Claude, napríklad súbor `CLAUDE.md` |
| **Memory** | čo si Claude pamätá medzi konverzáciami |
| **Remote Control** | ovládanie tejto práce z iného zariadenia |
| **Connectors** | pripojené služby, na ktoré Claude dosiahne |
| **Changes** | koľko riadkov pribudlo (zelené) a ubudlo (červené) oproti hlavnej verzii projektu |
| **Create PR** | pripraví návrh na zlúčenie tvojej vetvy do hlavnej |

**Na čo si dať pozor**

- **Connectors:** ak máš pripojený napríklad e-mail, Claude naň dosiahne aj pri práci na tomto projekte. Nechaj pripojené len to, čo potrebuješ.
- **Create PR:** na začiatok ho nepotrebuješ, neklikaj naň.
- **Veľké čísla v Changes** ešte neznamenajú neuloženú prácu. Či máš všetko uložené, zistíš otázkou „Čo som zmenil(a) a ešte neuložil(a)?“

## Kurz

Platí, len ak máš v projekte [kurz](../courses/index.md).

| Napíš | Čo sa stane |
|---|---|
| `/course` | začne kurz alebo v ňom pokračuje |
| `/quiz` | preskúša lekciu (5 otázok, treba 4) |
| `/progress` | ukáže, kde si |
| `/exam` | skontroluje praktickú úlohu |

## Tvoja práca

| Napíš | Čo sa stane |
|---|---|
| `/knife téma` | pomôže ti napísať nový záznam |
| `/done 4 poznámka` | dá fajku v [hárku](./moj-harok.md) a zapíše krok do denníka |
| `/local-web` alebo „Ukáž mi môj web.“ | spustí živý náhľad na tvojom počítači |
| `/local-web build` alebo „Zostav môj web a ukáž mi ho.“ | zostaví web aj s vyhľadávaním a zobrazí ho |
| `/local-web stop` | zastaví ho |
| „Ulož moju prácu.“ | uloží zmeny do Gitu (commit) |
| „Pošli to na GitHub.“ | odošle ich na internet (push) |
| „Čo som robil(a) naposledy?“ | prejde denník |

## Git: cestovanie v čase

Stačí napísať vetu v prvom stĺpci. Príkaz v druhom je to, čo Claude spustí. Môžeš ho napísať aj sám(a) do terminálu v priečinku projektu.

| Napíš Claude | Príkaz | Čo to urobí |
|---|---|---|
| „Čo som zmenil(a) a ešte neuložil(a)?“ | `git status` | vypíše neuložené súbory |
| „Ukáž, čo sa v nich zmenilo.“ | `git diff` | riadky pred a po (bez úplne nových súborov) |
| „Ulož moju prácu.“ | `git add <súbor>`, potom `git commit -m "Čo som urobil(a)"` | nová zastávka v čase, zatiaľ len u teba |
| „Pošli to na GitHub.“ | `git push` | odošle zastávky na internet |
| „Stiahni najnovšie z GitHubu.“ | `git pull` | prinesie zmeny z GitHubu |
| „Ukáž históriu.“ | `git log --oneline` | zoznam zastávok s ich skratkami |
| „Ukáž, ako vyzeral tento súbor v zastávke `a1b2c3d`.“ | `git show a1b2c3d:cesta/k/suboru.md` | len ukáže, nič nemení |
| „Vráť tento súbor do stavu zo zastávky `a1b2c3d`.“ | `git restore --source=a1b2c3d -- cesta/k/suboru.md` | prepíše súbor starou verziou |

**Pozor pri vracaní:** neuložené zmeny v tom súbore sa stratia. Najprv ulož.

## Nastavenia

### Kto si pre Git a GitHub

Toto sa robí raz na každom počítači. Ako to celé funguje, je v článku [Ako sa Claude dostane na GitHub](./pristup-na-github.md).

| Napíš Claude | Príkaz |
|---|---|
| „Som prihlásený(á) do GitHubu?“ | `gh auth status` |
| „Prihlás ma do GitHubu.“ | `gh auth login` (potvrdíš v prehliadači) |
| „Nastav moje meno pre Git na Meno Priezvisko.“ | `git config --global user.name "Meno Priezvisko"` |
| „Nastav môj e-mail pre Git.“ | `git config --global user.email "tvoj@email"` |
| „Ako mám nastavený Git?“ | `git config --list` |

E-mail je súčasťou každej zastávky, takže vo verejnom repozitári ho uvidí ktokoľvek. Ak to nechceš, zapni si na GitHube v **Settings → Emails** voľbu **Keep my email addresses private** a použi adresu `…@users.noreply.github.com`, ktorú tam uvidíš.

### Tvoj projekt

Nastavenia sú v súbore `config/global.yml`. Nemusíš ho otvárať, povedz Claude, čo chceš zmeniť.

| Nastavenie | Napríklad napíš | Ako sa mení |
|---|---|---|
| `author`: meno autora | „Zmeň autora na …“ | `/setup` |
| `site_title`: názov webu | „Premenuj môj web na …“ | `/setup` |
| `license`: licencia obsahu | „Zmeň licenciu na …“ | `/setup` |
| `default_locale`: jazyk nových záznamov (`sk`, `en`) | „Nové záznamy zakladaj po anglicky.“ | `/setup` |
| `language`: jazyk, v ktorom s tebou hovorí AI | „Hovor so mnou po česky.“ | `/setup` |
| `site_url`: verejná adresa webu | „Nastav adresu môjho webu na …“ | riadok v súbore |
| `diary`: denník | „Vypni denník.“ | riadok `diary: "false"` v súbore |

Po zmene povedz „Ulož moju prácu.“, aby sa nastavenie zapísalo do Gitu.

## Keď niečo nejde

| Napíš | Čo sa stane |
|---|---|
| `/helpme` | zistí stav a navrhne ďalší krok |
| „Nerozumiem, vysvetli to jednoduchšie.“ | to isté inými slovami, s príkladom |
| „Toto vidím na obrazovke: …“ a snímka | poradí, čo s chybou |
| „Nerob nič, len mi povedz, čo chceš urobiť.“ | najprv plán, potom klik |
| „Vráť poslednú zmenu.“ | ukáže, čo sa vráti, a spýta sa |

## Raz na začiatku

| Napíš | Čo sa stane |
|---|---|
| `/setup` | nastaví autora, názov webu, licenciu a jazyk |

Heslá, prihlasovacie kódy a platobné údaje do chatu nikdy nepíš.
