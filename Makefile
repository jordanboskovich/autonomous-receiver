PYTHON ?= python3

.PHONY: test test-field test-bot test-heap test-grid test-threat test-path test-scenario \
        bench-heap bench-path demo clean

test:
	$(PYTHON) -m unittest discover -s tests -t . -v

test-field:
	$(PYTHON) -m unittest tests.test_field -v
test-bot:
	$(PYTHON) -m unittest tests.test_bot -v
test-heap:
	$(PYTHON) -m unittest tests.test_min_heap -v
test-grid:
	$(PYTHON) -m unittest tests.test_grid_graph -v
test-threat:
	$(PYTHON) -m unittest tests.test_threat_field -v
test-path:
	$(PYTHON) -m unittest tests.test_pathfinder -v
test-scenario:
	$(PYTHON) -m unittest tests.test_scenario_loader -v

bench-heap:
	$(PYTHON) -m benchmarks.bench_heap
bench-path:
	$(PYTHON) -m benchmarks.bench_pathfinding

demo:
	mkdir -p plots
	$(PYTHON) main.py scenarios/slant.json --compare --save plots/slant.png
	$(PYTHON) main.py scenarios/post.json  --compare --save plots/post.png
	$(PYTHON) main.py scenarios/fade.json  --compare --save plots/fade.png

clean:
	rm -rf __pycache__ */__pycache__ plots
