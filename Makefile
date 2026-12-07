PYTHON ?= python3

.PHONY: check
check:
	$(PYTHON) -B -m unittest discover -s tools/install-guide
	$(PYTHON) -B -m unittest discover -s tools/http-smoke
	$(PYTHON) -B -m unittest discover -s examples/manual-ledger
