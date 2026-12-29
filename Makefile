# Skratky. Logika je v knife.py, ktorý funguje aj bez make (Windows: python knife.py dev).
PYTHON ?= python3
LOCALE ?= sk
OPTS ?=
FM_TOOL := core/scripts/tools/fix_frontmatter.py

.DEFAULT_GOAL := help
.PHONY: help 	@grep -E '^[A-Za-z0-9_-]+ dev build build-fast build-clean serve knifes-overview knifes-new new-item-instance S21-sdlc-new Q21-q12-new FM10-audit FM20-fix-dry FM20-fix-apply
help: ## Zoznam príkazov
	@grep -E '^[A-Za-z0-9_-]+:.*## ' Makefile | sed 's/:.*## /|/' | awk -F'|' '{printf "  %-20s %s\n", $$1, $$2}'

dev: ## Živý náhľad
	$(PYTHON) knife.py dev

build: ## Zostavenie webu
	$(PYTHON) knife.py build

build-fast: ## Zostavenie bez minifikácie
	$(PYTHON) knife.py build --fast

build-clean: ## Zostavenie od čistého stavu
	$(PYTHON) knife.py build --clean

serve: ## Zobrazí zostavený web
	$(PYTHON) knife.py serve

knifes-overview: ## Prehľady List, Blog, Details
	$(PYTHON) knife.py overview

knifes-new: ## Nová KNIFE: name='...' [title='...'] [id=K000123]
	$(PYTHON) knife.py new knife "$(name)" --locale $(LOCALE) $(if $(title),--title "$(title)") $(if $(id),--id $(id))

new-item-instance: ## TYPE=knife|sdlc|7ds|q12 NAME=... [TITLE='...']
	$(PYTHON) knife.py new $(TYPE) "$(NAME)" --locale $(LOCALE) $(if $(TITLE),--title "$(TITLE)")

S21-sdlc-new: ## SDLC_NAME=... SDLC_TITLE='...'
	$(PYTHON) knife.py new sdlc "$(SDLC_NAME)" --locale $(LOCALE) $(if $(SDLC_TITLE),--title "$(SDLC_TITLE)")

Q21-q12-new: ## Q12_NAME=... Q12_TITLE='...'
	$(PYTHON) knife.py new q12 "$(Q12_NAME)" --locale $(LOCALE) $(if $(Q12_TITLE),--title "$(Q12_TITLE)")

FM10-audit: ## Kontrola frontmatteru
	$(PYTHON) knife.py check

FM20-fix-dry: ## Ukáže opravy frontmatteru
	$(PYTHON) $(FM_TOOL) --root content/docs --dry-run $(OPTS)

FM20-fix-apply: ## Zapíše opravy frontmatteru
	$(PYTHON) $(FM_TOOL) --root content/docs --apply $(OPTS)
