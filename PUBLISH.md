# SDK repo layout and publishing

This directory is meant to be its **own Git repo**: the repo root contains the three SDK folders and this README.

## 1. Make `sdk/` the Git repo (one-time)

From the **main trimis.ro project root** (parent of `sdk/`), you have two options.

### Option A: Repo root = `sdk/` (recommended)

Create a new repo (e.g. `trimis-sdks` or `trimis-ro`) and push **only** the contents of `sdk/` as the repo root:

```bash
cd /var/www/trimis.ro/sdk
git init
git add nodejs/ python/ php/ README.md .gitignore PUBLISH.md
# Exclude index.php if you want the repo to be only the 3 packages
git commit -m "Trimis SDKs - Node.js, Python, PHP"
git branch -M main
git remote add origin https://github.com/elvmp/trimis-sdks.git
git push -u origin main
```

Then the repo root has: `nodejs/`, `python/`, `php/`, `README.md`, `.gitignore`, `PUBLISH.md`.

### Option B: Repo folder inside `sdk/`

If you prefer a subfolder to be the repo (e.g. `sdk/repo/` with the 3 folders inside):

- Create `sdk/repo/nodejs`, `sdk/repo/python`, `sdk/repo/php` and copy each SDK there.
- Run `git init` inside `sdk/repo/`, add the three folders, push.

Option A is simpler and standard (repo root = the three packages).

## 2. Publishing each SDK

- **Node.js:** From `nodejs/` run `npm publish` (see `nodejs/PUBLISH-INSTRUCTIONS.md`).
- **Python:** From `python/` run `python -m build` then `twine upload dist/*` (see `python/PUBLISH-INSTRUCTIONS.md`).
- **PHP:** Packagist expects `composer.json` at the **repo root**. So either:
  - Push the contents of `php/` to a **separate** repo (e.g. `trimis-php`) with that content at the root, then submit that URL to Packagist, or
  - Use the same monorepo and a “subtree split” or script that publishes only `php/` to a Packagist-ready repo.
