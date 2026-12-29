---
title: "Ako sa Claude dostane na GitHub"
---

# Ako sa Claude dostane na GitHub

Claude nemá vlastný účet na GitHube. Spúšťa na tvojom počítači programy `git` a `gh` (GitHub CLI) a tie použijú **tvoje prihlásenie**, ktoré je na počítači uložené.

| Čo | Na čo je |
|---|---|
| prihlásenie do Claude | aby AI vôbec fungovala |
| priečinok otvorený v Claude | kde smie pracovať so súbormi |
| prihlásenie do GitHubu | aby sa zmeny dali poslať na internet |

Sú to tri samostatné veci. Jedna nenahradí druhú.

## Bežná cesta: prihlásenie cez prehliadač

Toto na bežnú prácu stačí. Žiadny súbor `.env` ani token nevyrábaš. Napíš Claude:

```
Prihlás ma do GitHubu cez prehliadač (gh auth login, HTTPS) a nastav Git, aby toto prihlásenie používal (gh auth setup-git). Potom over, že to funguje. Token ani heslo odo mňa nepýtaj do chatu.
```

1. Claude ti ukáže jednorazový kód a otvorí prehliadač.
2. Na GitHube sa prihlásiš, vložíš kód a potvrdíš prístup.
3. `gh` si token uloží do úložiska hesiel tvojho systému. Ak žiadne nenájde (stáva sa na Linuxe), uloží ho do obyčajného textového súboru; kde, ukáže `gh auth status`.

| Chcem | Príkaz |
|---|---|
| zistiť, či som prihlásený(á) | `gh auth status` |
| odhlásiť tento počítač | `gh auth logout` |
| zrušiť prístup úplne (napr. stratený notebook) | na GitHube **Settings → Applications → Authorized OAuth Apps → GitHub CLI → Revoke** |

## Kam všade sa takto dostane

Prístup nie je obmedzený na jeden repozitár ani na priečinok, ktorý máš otvorený. Claude na GitHube smie približne to, čo smie tvoj účet.

| Repozitár | Dostane sa doň? |
|---|---|
| tvoje vlastné, verejné aj súkromné | áno |
| repozitáre organizácie, do ktorých máš prístup | áno, s rovnakými právami ako ty (čítať alebo aj zapisovať) |
| repozitáre organizácie, do ktorých prístup nemáš | nie |

Organizácia môže prístup aplikáciám obmedziť. Vtedy musí GitHub CLI najprv schváliť jej správca, pri firemnom jednotnom prihlásení (SSO) ho musíš pre organizáciu ešte potvrdiť.

Priečinok otvorený v Claude určuje, s ktorými súbormi pracuje, nie kam na GitHube dosiahne. Preto si prečítaj, čo chce spustiť, skôr než to povolíš.

## Čo je overené

Na Macu, `gh auth status` a skúšobné odoslanie s prihlásením cez prehliadač:

| Kde beží Claude | Stav |
|---|---|
| aplikácia Claude, Code → Local | vyskúšané |
| VS Code | vyskúšané |
| terminál | vyskúšané |
| Windows a Linux | nevyskúšané |
