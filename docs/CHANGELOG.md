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
- feat: new look (M2, first slice): sidebar and topbar on every page, light and dark theme, new Home page with "Continue reading", word-status cards, 14-day activity chart and recent texts. The old book list is now "My texts". (F-DASH-01, F-DASH-02, F-DASH-03, F-SET-01)
- feat: fonts, icons and charts are bundled; no internet needed to display any page.
- build: CI actions updated to versions that run on Node 24 (checkout v6, setup-python v6, upload-artifact v7).
- feat: Home, sidebar and topbar now use daisyUI components; narrower 768px content column.
- build: stylesheet compiled with Tailwind CSS and daisyUI; non-Windows packaging removed.
