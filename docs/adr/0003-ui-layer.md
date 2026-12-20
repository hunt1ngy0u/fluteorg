# ADR 0003: UI layer on top of Lute (M2, first slice)

Status: accepted for the first slice; Tailwind/DaisyUI decision open

## Decision
- The new look is added without editing `lute/`:
  - `desktop/ui/templates/base.html` shadows Lute's `base.html` (the app's Jinja loader is wrapped so our folder is searched first). Every Lute page gets the new sidebar and topbar. Pages that set `hide_top_menu` (the reader) keep Lute's bare layout until they are redesigned.
  - `/` is now the new Home page. Lute's book list moved to `/texts` ("My texts"). Home first calls Lute's own `index` view and honors its redirect, so Lute's automatic backup still triggers.
  - Static files are served from `/fluteorg-static/` and are all bundled: Plus Jakarta Sans, Inter and Literata (variable woff2), Lucide icons (SVG, drawn as CSS masks so they follow text color), Chart.js 4.6.3. Versions and licenses are listed in `desktop/ui/static/vendor/VERSIONS.md`.
- Old Lute pages are shown inside a light surface (`.fl-legacy`) in both themes, so their own styles stay readable until each page is redesigned.
- Dashboard SQL lives in one module, `desktop/ui/dashboard.py`.
- Lute's global `a:link` / `a:visited` colors are more specific than a class, so our links restate their colors with `:link` / `:visited` selectors.

## Not done yet (deviation from docs/DESIGN.md section 4)
Tailwind CSS v4 and DaisyUI are not used in this slice. The shell and Home are about 250 lines of plain CSS over `tokens.css`, which needs no build step. Adopt Tailwind/DaisyUI when the reader panel and forms are built, or drop them from DESIGN.md if the plain approach stays manageable. Decide before M3.

## Consequences
- Dark theme fully applies to the shell and Home; old Lute pages stay light inside the shell.
- Language names inside books (Lute data) are not translated; shell strings are in English and Bahasa Indonesia.
