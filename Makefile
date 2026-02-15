install:
	poetry install

run:
	poetry run database

build:
	poetry build

publish:
	poetry publish --dry-run

package-install:
	python3 -m pip install dist/*.whl

lint:
	poetry run ruff check .

fix:
	poetry run ruff check --fix .

clean:
	rm -rf db_storage db_meta.json .venv