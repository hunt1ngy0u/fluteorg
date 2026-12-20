# CLAUDE.md

Instructions for AI agents working in this repository.
Read `PRD.md` before any non-trivial change. The PRD defines what to build. This file defines how to build it.

---

## 1. Project

Lute Desktop is a cross-platform desktop app for learning languages by reading text.
It is a derivative of LuteOrg/lute-v3 (Python, Flask, SQLite), packaged as a native-feeling desktop app.

**The single most important product rule:**
An end user installs the app with an installer and double-clicks it. They must never need a terminal, a Python install, a config file, an environment variable, or any manual setup. Every change must preserve this.

## 2. Stack

- Language: Python (version pinned in `pyproject.toml`)
- Web layer: Flask, running on `127.0.0.1` on a free random port, in a background thread
- Window shell: pywebview
- Database: SQLite, file in the user data directory
- Packaging: PyInstaller (or briefcase, if the ADR says so)
- Installers: Inno Setup or WiX (Windows), `.dmg` (macOS), AppImage or `.deb` (Linux)
- Tests: pytest
- Lint and format: black, pylint (configs already in the repo)

If a stack choice is not in `docs/adr/`, do not change it. Propose the change in an ADR first.

## 3. Repository layout

```
lute/              Core Lute code (parsing, terms, status, dictionary). Must not import GUI code.
desktop/           Desktop shell: pywebview window, server startup, first-run logic, paths.
desktop/paths.py   The only place that decides where user data lives.
packaging/         PyInstaller spec, installer scripts, icons.
tests/             Mirrors the source layout.
docs/adr/          Architecture decision records.
PRD.md             Product requirements. Source of truth for scope.
```

Run `tasks.py` and `devstart.py` to see how the project already builds and tests. Do not invent commands. If a command is missing, add it to `tasks.py` and note it in the PR description.

## 4. Architecture rules

1. **Core does not depend on the UI.** `lute/` must not import Flask request objects, pywebview, or anything from `desktop/`. Business logic goes in services that take plain arguments and return plain data.
2. **Routes are thin.** A Flask route parses input, calls a service, and returns a response. No SQL and no business rules inside routes.
3. **Database access goes through one layer.** Do not scatter raw SQL across modules.
4. **Desktop code is the only place that knows about ports, windows, and OS paths.**
5. **No hard-coded absolute paths.** Use `desktop/paths.py`.
6. **No global mutable state** except the app container created at startup.

## 5. First-run and zero-config rules (hard requirements)

These come from PRD section 6.1 and must always hold:

- The app starts with no arguments, no environment variables, and no config file present.
- On first launch, the app creates the data directory, creates `lute.db`, runs all migrations, and writes default settings to `config.json`. The user does nothing.
- If `config.json` is missing or corrupt, regenerate it with defaults and log a warning. Never crash.
- The server picks a free port. Never hard-code a port. Never expose the server beyond `127.0.0.1`.
- Only one instance may run. A second launch focuses the existing window.
- Startup failures show a plain-language dialog (Bahasa Indonesia or English, based on settings or system locale). Never show a Python traceback to the user. Write the full traceback to the log file.
- Optional features (external dictionaries, AI features, updates) are configured from the GUI. Their absence must never block startup.
- Any new dependency must be bundled by the packaging step. Verify this by running the packaged build on a clean machine or VM, not only from source.

## 6. Data and privacy rules

- All user data stays on the local machine.
- Do not add telemetry, analytics, crash reporting, or network calls without an ADR and a PRD change.
- Only network calls allowed by default: the update check, and dictionary lookups the user explicitly enables.
- Never write user text, word lists, or database contents to logs. Log IDs and counts only.
- Backups and exports must be plain files the user can open. Do not encrypt them without an ADR.

## 7. Working rules for the agent

### Before coding
1. Read `PRD.md`, the relevant section of this file, and any related ADR.
2. Restate the task in one or two sentences and check it against the PRD scope (section 5). If the task is out of scope for the MVP, stop and ask.
3. For changes that affect architecture, packaging, data format, or dependencies, write an ADR in `docs/adr/` before writing code.

### While coding
4. Make small, reviewable changes. One concern per commit.
5. Write tests first for new core logic. Bug fixes start with a failing regression test.
6. Keep existing Lute behavior unless the PRD says otherwise. Upstream compatibility matters: keep changes to `lute/` minimal and document each one.
7. Do not modify parsers or tokenizers without tests that cover the affected language.
8. Do not copy text, layouts, or assets from third-party screenshots. Use them only as inspiration. Build components from our own design tokens.
9. Keep the MIT `LICENSE` file and the upstream attribution in `README.md` intact.

### Before reporting done
10. Run the full test suite and lint. Report the actual output, not a summary of what you expect.
11. If you changed anything in `desktop/`, `packaging/`, or startup code, verify the first-run path: delete the data directory, start the app, confirm the window opens and the database is created.
12. If you changed packaging, build the bundle and confirm it runs without a terminal.
13. Update `docs/CHANGELOG.md` for user-visible changes.

## 8. Design rules

- Design tokens live in one file (for example `desktop/ui/tokens.css`). No hard-coded colors or font sizes in components.
- Base palette comes from the app icon: deep indigo to cyan gradient. Confirm exact values with the owner before finalizing.
- Support light and dark themes from the start.
- Every interactive element must be reachable by keyboard and show a visible focus state.
- Text contrast must meet WCAG AA.
- Do not add a login, sign-up, paywall, checkout, streak, or leaderboard screen. These are out of scope.

## 9. Localization

- All user-facing strings go through the translation layer. No hard-coded strings in templates or dialogs.
- MVP languages: Bahasa Indonesia and English. Add keys to both files in the same change.

## 10. Error handling

- Catch exceptions at the boundary (startup, route, background task) and convert them into user-friendly messages.
- Log full details to `logs/` with a timestamp and a short error ID. Show the error ID in the dialog so the user can report it.
- Never silently swallow an exception.

## 11. Commit and PR conventions

- Conventional commits: `feat:`, `fix:`, `refactor:`, `test:`, `docs:`, `build:`, `chore:`.
- PR description includes: what changed, which PRD requirement IDs it covers (for example F-INS-04), how it was tested, and whether the zero-config path was verified.

## 12. Definition of done

A task is done only when all of these are true:
- [ ] Matches a PRD requirement or an approved ADR
- [ ] Tests added or updated, full suite passes
- [ ] Lint passes
- [ ] No terminal, config, or manual step is required for the end user
- [ ] First-run path verified if startup, packaging, or data code changed
- [ ] No network calls or telemetry added without approval
- [ ] Changelog updated for user-visible changes

## 13. When in doubt

- Scope question: check PRD section 5.
- Architecture question: check or write an ADR.
- User experience question: choose the option that requires the least action from a non-technical user.
- Anything that would require the user to open a terminal: it is not acceptable. Find another way.
