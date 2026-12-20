# Changelog

## Unreleased

- feat: desktop shell (M1): opens in its own window, no terminal or browser needed. (F-INS-03, F-INS-04)
- feat: first launch creates the data folder, database and settings automatically. (F-INS-05, F-DAT-03)
- feat: local server on 127.0.0.1 with a free port chosen by the system. (F-INS-06)
- feat: only one copy runs; opening again brings the existing window to the front. (F-INS-07)
- feat: friendly error window with an error code instead of technical text; details go to the log. (CLAUDE.md section 10)
- feat: Help menu item to open the log folder.
- build: one-folder PyInstaller bundle (about 108 MB on Linux).
- build: GitHub Actions workflow builds, tests and packages the Windows installer (.exe) and runs the packaged app's selftest. macOS (.dmg) and Linux (.deb) are paused for now; `packaging/linux/build_deb.sh` is kept for later. (F-INS-01)
