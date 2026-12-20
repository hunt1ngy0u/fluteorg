# ADR 0001: Desktop shell without changing `lute/`

Status: accepted (M1)

## Decision
- pywebview window loads the Flask app served by waitress on `127.0.0.1`, port 0 (the OS picks a free port, so there is no find-then-bind race).
- All desktop code lives in `desktop/`. `lute/` is untouched; `desktop/` imports `lute`, never the reverse.
- The Lute core is configured with a generated `lute_config.yml` (ENV prod, DATAPATH = our data folder). Lute's own `config.yml` and its default data folder (`Lute3`) are not used.
- Single instance: exclusive lock file plus `instance.json` (port, random token). A second launch POSTs to `/__fluteorg/focus` with the token; the running instance restores its window.
- Packaging: PyInstaller one-folder, `console=False`. Lute resolves paths like `<pkg>/setup/../schema/x.sql`, which fail if the folder is absent, so the spec adds a marker file to every `lute` package folder.

## Consequences
- Upstream merges stay easy (no edits in `lute/`).
- `lute/db/language_defs` is a git submodule and must be present at build time (the spec bundles it).
- Parser plugins (entry points) are not bundled; only Lute's built-in parsers ship in the MVP.
