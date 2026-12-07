.PHONY: sync check install-antigravity install-cursor install-claude

sync:
	python3 scripts/sync_harness.py

check:
	python3 scripts/sync_harness.py --check

# Symlink this repo as a local plugin for common harnesses
install-antigravity: check
	mkdir -p $(HOME)/.gemini/config/plugins
	ln -sfn $(CURDIR) $(HOME)/.gemini/config/plugins/tstack

install-cursor: check
	mkdir -p $(HOME)/.cursor/skills
	@for d in $(CURDIR)/skills/*/; do \
		name=$$(basename "$$d"); \
		ln -sfn "$$d" "$(HOME)/.cursor/skills/$$name"; \
	done

install-claude: check
	mkdir -p $(HOME)/.claude/skills
	@for d in $(CURDIR)/skills/*/; do \
		name=$$(basename "$$d"); \
		ln -sfn "$$d" "$(HOME)/.claude/skills/$$name"; \
	done
