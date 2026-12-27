.PHONY: check build preview
check:
	python3 -B -m unittest discover -s evaluation -v
	python3 -B scripts/check.py

build: check
	quarto render book
	python3 -B scripts/check.py --html

preview: build
	python3 -m http.server 8000 --bind 127.0.0.1 --directory book/_book
