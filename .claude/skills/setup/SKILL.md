---
name: setup
description: One-time setup of a cloned repository (author, site name, license, language)
---

**Jazyk rozhovoru:** `language` v `config/global.yml`; ak je prázdny, jazyk, ktorým píše používateľ. Obsah zo súborov v inom jazyku prelož.

1. Prečítaj `config/global.yml` a `git config user.name`. Ak je `setup_done: "true"`, povedz to a spýtaj sa, či chce používateľ niečo zmeniť.
2. Po jednej otázke sa spýtaj na: meno autora (navrhni meno z Gitu), názov webu, licenciu obsahu (predvolene CC-BY-4.0), jazyk nových záznamov (sk alebo en), jazyk rozhovoru s AI (ľubovoľný).
3. Spusti `python knife.py setup --yes --author "…" --title "…" --license "…" --locale sk --language sk` (na macOS a Linuxe `python3`). Súbory needituj ručne.
4. Ukáž, čo sa zmenilo. Necommituj bez pokynu.

Autora platformy (pätička, `LICENSE`, sekcia „Autor“ v README) nemeň.
