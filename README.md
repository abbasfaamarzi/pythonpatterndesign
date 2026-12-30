# pythonpatterndesign

A Python utility library.

## Installation

```bash
pip install pythonpatterndesign
```

## Quick start

```python
import pythonpatterndesign as pkg

print(pkg.__version__)
```

## Development

```bash
git clone https://github.com/abbasfaamarzi/pythonpatterndesign.git
cd pythonpatterndesign
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -e ".[dev]"
python -m ruff check src tests
python -m pytest
```

## Publishing a new release

```bash
git commit --allow-empty -m "chore(release): v0.1.0"
git push origin main
git tag v0.1.0
git push origin v0.1.0
```

The GitHub Actions workflow builds and publishes the package to PyPI via
Trusted Publishing (OIDC). No API token is required.

## License

MIT
