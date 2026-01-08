cli:
	python  -m  src.main_cli


web:
	fastapi dev src/main_web.py

test:
	pytest -v --tb=short --disable-warnings tests/