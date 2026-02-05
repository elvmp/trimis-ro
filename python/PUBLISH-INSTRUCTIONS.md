# Publishing trimis-python to PyPI (pip install trimis-python)

## Prerequisites

- PyPI account: https://pypi.org/account/register/
- Install: `pip install build twine`

## 1. Create PyPI API token

1. Go to https://pypi.org/manage/account/token/
2. Add API token, name it (e.g. `trimis-python`), copy the token (starts with `pypi-`).

## 2. Build

```bash
cd /var/www/trimis.ro/sdk/python
# Bump version in setup.py if needed
python -m build
```

## 3. Upload

```bash
export TWINE_USERNAME=__token__
export TWINE_PASSWORD=pypi-YOUR_TOKEN_HERE
twine upload dist/*
```

Or run `twine upload dist/*` and when prompted use Username: `__token__`, Password: your token.

## 4. Verify

- https://pypi.org/project/trimis-python/
- Users: `pip install trimis-python`

## Re-publishing

Edit `version="1.0.0"` in `setup.py`, then run `python -m build` and `twine upload dist/*` again.
