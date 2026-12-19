.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1962 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1962 demo
grafico:
	./bin/ara1962 grafico assets/grafico.svg
serve:
	./bin/ara1962 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1962 grafico /tmp/ara1962-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1962-grafico-check.svg
	./bin/ara1962 demo > /dev/null
	./bin/ara1962 banchan exemplo/banchan.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
