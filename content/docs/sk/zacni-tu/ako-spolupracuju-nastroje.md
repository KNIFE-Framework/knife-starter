---
title: "Ako spolupracujú nástroje s AI"
---

# Ako spolupracujú nástroje s AI

## Celá cesta

![Ja pracujem na svojom počítači, ktorý sa spája s GitHubom, umelou inteligenciou a zápisníkom](./img/spolupraca.png)

| Krok | Čo sa stane | Ako často |
|---|---|---|
| 1. Kópia | zo štartéra vznikne na GitHube **tvoj vlastný** repozitár | raz |
| 2. Clone | z tvojho repozitára sa stiahne pracovný priečinok k tebe | raz na každom počítači |
| Úpravy a commit | pýtaš sa, Claude upravuje súbory a uloží zastávku s dátumom | stále |
| 3. Push | zastávky sa odošlú na server | na konci každej práce |

Na obrázku je **COPY** krok 1, **CLONE** krok 2 a **PUSH** krok 3. Iné nástroje s AI sú na ňom pre úplnosť, tento štartér je pripravený pre Claude.

Kroky 1 a 2 za teba urobí Claude po správe zo stránky [Začni tu](./index.md). Do štartéra nič neposielaš.

**Push nie je zverejnenie webu.** Je to záloha a uloženie na server. Súkromný repozitár ostáva súkromný.

## Kde beží práca

Claude sa dá ovládať z viacerých okien. Tvoja práca pritom leží na jednom z dvoch miest:

- **na tvojom počítači**, v priečinku `moj-knife`,
- **v cloude**, teda na počítačoch firmy Anthropic, ktoré si berú kópiu z GitHubu.

Samotná umelá inteligencia beží vždy na serveroch Anthropic. Pri práci na tvojom počítači ostávajú súbory u teba a to, čo Claude potrebuje prečítať, sa mu posiela.

## Čo sa medzi rozhovormi zdieľa

![Každý rozhovor má vlastný kontext; spoločné sú súbory v priečinku, do chatu sa dá nahrať kópia súboru](./img/zdielanie.png)

**Kontext** je to, čo AI práve „má pred sebou“: tvoje správy, jej odpovede a súbory, ktoré prečítala. Nový rozhovor začína bez neho.

| Druh prepojenia | Čo to znamená |
|---|---|
| **Spoločné súbory** | iný rozhovor si prečíta, čo ten prvý zapísal |
| **Prenesený rozhovor** | cez `/resume` alebo `--teleport` pokračuješ v tom istom rozhovore inde |
| **Prístup na diaľku** | cloud alebo mobil smie používať nástroje a súbory na tvojom počítači, kým to dovolíš a počítač beží |

Čo má platiť v každom rozhovore, nechaj zapísať do súboru, napríklad: „Zapíš toto do CLAUDE.md.“

### Kam všade Claude dosiahne

| Situácia | Čo platí |
|---|---|
| Otvorený priečinok a jeho podpriečinky | číta ich; úpravy potvrdzuješ podľa povoľovacieho režimu |
| Súbory mimo priečinka, režim **Manual** | pred čítaním aj zápisom sa opýta |
| Príkaz v termináli, ktorý **schváliš** | dosiahne všade, kam tvoj používateľský účet |
| Pripojený počítač (z chatu, webu, mobilu) | súbory aj aplikácie, kým prepojenie nevypneš |

Preto Claude otváraj v priečinku projektu, nie v domovskom priečinku či na celom disku, a pred schválením príkazu si prečítaj, čo spraví. Podrobnosti (po anglicky): https://code.claude.com/docs/en/security

### Ako si rozhovory odovzdávajú informácie

| Cesta | Kedy |
|---|---|
| Súbor v priečinku | rozhovory na tom istom počítači ho vidia hneď, netreba ani commit |
| Commit (lokálny Git) | to isté, navyše vidíš históriu a vieš sa vrátiť |
| Push a pull cez GitHub | iný počítač alebo cloud |
| `/resume`, `--teleport` | pokračuješ v tom istom rozhovore v inom okne |
| Nahratie súboru do chatu | chat dostane kópiu; keď súbor doma zmeníš, nahraj ho znova |
| Konektory (napríklad Google Drive) | rozhovor si prečíta dokument zo služby, ktorú si pripojil(a) |

**Claude Platform** (https://platform.claude.com) je ešte iné miesto: pre programátorov, s API kľúčmi a platbou podľa spotreby. Na tento kurz ho nepotrebuješ, ak máš predplatné Claude.

## Okná Claude a ich prepojenie

![Okná Claude: web, VS Code, terminál a Claude Desktop a ako sa medzi nimi prenáša rozhovor](./img/okna.png)

Obyčajné rozhovory na `claude.ai` (karta **Chat**) nie sú Claude Code a s priečinkom `moj-knife` nepracujú.

## Okná

| Okno | Kde beží práca | Kde ten rozhovor uvidíš ešte |
|---|---|---|
| Terminál | tvoj počítač | VS Code, aplikácia Claude cez `/resume` |
| VS Code | tvoj počítač | terminál |
| Aplikácia Claude, karta Code | tvoj počítač alebo cloud | cloudové rozhovory aj na webe a mobile |
| Web `claude.ai/code` | cloud | aplikácia Claude, mobil, VS Code (záložka **Cloud**) |

Či VS Code ukáže rozhovory z tvojho počítača, ktoré vznikli v aplikácii Claude, dokumentácia neuvádza.

## Čo sa zdieľa

| Čo | Na tvojom počítači (všetky okná) | V cloude |
|---|---|---|
| Súbory v priečinku | áno | len to, čo je uložené na GitHube |
| Tvoje zápisy KNIFE | áno | až po uložení na GitHub |
| Progres z kurzu (`student/`) | áno | **nie**, na GitHub sa neukladá |

**Kurzy preto rob na svojom počítači**, v aplikácii Claude alebo vo VS Code.

## Ovládanie na diaľku

Príkaz `/remote-control` ti dovolí riadiť prácu z webu alebo mobilu. Práca pritom stále beží na tvojom počítači, takže musí zostať zapnutý.

Viac (po anglicky): https://code.claude.com/docs/en/platforms

## Viac okien naraz: pravidlá

Môžeš mať naraz otvorený VS Code aj aplikáciu Claude. **Konverzácie o sebe nevedia, ale počítač majú spoločný** (platí pre režim Local).

| Čo | Spoločné? |
|---|---|
| súbory v priečinku a história v Gite | áno |
| prihlásenie na GitHub | áno |
| bežiaci náhľad webu (port 3000) | áno, otvoríš ho z ktoréhokoľvek prehliadača na tomto počítači |
| rozhovor a to, čo ste si povedali | nie |
| vedomie „tento web som spustil ja“ | nie |

**Štyri pravidlá:**

1. **Kde si niečo spustil(a), tam to aj ukonči.** Web spustený vo VS Code zastav cez `/local-web stop` vo VS Code. Iná konverzácia ho nespustila, preto ho nevypne.
2. **Na súboroch naraz pracuje len jedno okno.** Inak môže jedna zmena prepísať druhú.
3. **Prácu si odovzdávaj cez Git, nie cez pamäť.** V prvom okne povedz „Ulož moju prácu.“, v druhom „Čo som robil(a) naposledy?“
4. **Keď nevieš, v ktorom okne si, opýtaj sa:** „V akom priečinku pracuješ a čo si v tejto konverzácii spustil?“

## Od úpravy po automatizáciu

![Claude upraví súbory, vznikne commit, push ho pošle na GitHub a tam môže GitHub Actions spustiť program](./img/push.png)

- **Push sa sám nerobí.** Claude ho spraví, keď oň požiadaš, napríklad „Ulož moju prácu na GitHub.“ Automatický push sa dá nastaviť, štartér ho nenastavuje.
- **GitHub Actions** spustí po pushi obyčajný program, ktorý pri rovnakom vstupe urobí to isté. AI na to netreba. Beží však na serveroch GitHubu, takže dôležitý program maj tak, aby sa dal spustiť aj u teba (pozri [Bezpečnosť a nezávislosť](./bezpecnost-a-nezavislost.md)).
