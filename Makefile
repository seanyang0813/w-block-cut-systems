.PHONY: check python artifacts lean

python:
	uv run pytest

artifacts:
	uv run python -m huang_hurwitz.package_verify

lean:
	lake build Huang HuangTest

check: python artifacts lean
