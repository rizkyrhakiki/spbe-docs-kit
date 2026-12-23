PYTHON ?= python3

.PHONY: check test validate package

check: validate test

validate:
	$(PYTHON) scripts/check_repository.py

test:
	$(PYTHON) -m unittest discover -s tests -v

package:
	$(PYTHON) scripts/check_repository.py
	$(PYTHON) scripts/package_skill.py
