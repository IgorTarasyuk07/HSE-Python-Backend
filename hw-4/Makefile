PYTHON := venv/bin/python

.PHONY: venv install_requirements run test clear

venv: $(PYTHON)

$(PYTHON):
	python3 -m venv venv

install_requirements: venv
	$(PYTHON) -m pip install -r requirements.txt

run:
	$(PYTHON) server.py

test:
	$(PYTHON) -m pytest -v test_controllers.py

clear:
	rm -rf venv
