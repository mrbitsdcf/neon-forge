.PHONY: validate install

validate:
	python3 scripts/validate_theme.py

install:
	@test -n "$(VAULT)" || (echo "Usage: make install VAULT=/absolute/path/to/vault" && exit 2)
	./install.sh "$(VAULT)"
