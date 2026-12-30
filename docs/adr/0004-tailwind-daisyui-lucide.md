# ADR 0004: Tailwind CSS, daisyUI and Lucide

Status: accepted (owner request). Closes the open decision in ADR 0003.

## Decision
- Styling: Tailwind CSS v4 through the standalone CLI (MIT). No Node.js.
- Components: daisyUI v5 (MIT), loaded as a local plugin file with `@plugin`. It is CSS only, so it works with Flask/Jinja templates. React libraries such as shadcn/ui do not fit this stack.
- Icons: Lucide (ISC) only, as local SVG files, as the current shell already does.
- CSS is compiled at build time (`invoke desktop-css`, to be added; also run in CI). The installed app needs neither the CLI nor a network.
- Versions of the CLI and plugin are pinned and recorded with licenses in `desktop/ui/static/vendor/VERSIONS.md`.

## Rules
- `tokens.css` stays the single source of colors. A custom daisyUI theme maps light and dark to those tokens; built-in daisyUI themes are disabled.
- Override daisyUI defaults to match PRD section 8 (10px radius, hairline borders, no shadows).

## Consequences
- Tailwind's base reset (preflight) can break the old Lute pages inside `.fl-legacy`. Leave preflight out until those pages are redesigned (0.7.0).
- The build machine downloads the CLI once. This does not affect the offline rule for end users.

## Implementation notes
- daisyUI classes use the prefix `d-`, because Lute already styles `.btn` and `.menu`.
- Lute resets `* { margin: 0; padding: 0 }` outside any cascade layer. `shell.css` restores daisyUI spacing with `revert-layer`; a new daisyUI component must be added to that selector.
- daisyUI reads `--border` as a width, so the color token is named `--line`.
- `static/css/app.css` is build output and is not committed. Run `invoke desktop-css` before starting from source.
