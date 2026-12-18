.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1838 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1838 demo
grafico:
	./bin/ara1838 grafico assets/grafico.svg
serve:
	./bin/ara1838 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1838 grafico /tmp/ara1838-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1838-grafico-check.svg
	./bin/ara1838 demo > /dev/null
	./bin/ara1838 plan exemplo/trip.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
