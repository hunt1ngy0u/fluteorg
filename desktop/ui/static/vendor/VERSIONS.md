# Vendored assets (all bundled, nothing loaded from the internet)

| Asset | Version | License | Source |
|---|---|---|---|
| Chart.js (`chartjs/4.6.3/chart.umd.min.js`) | 4.6.3 | MIT | npm `chart.js` |
| Lucide icons (`../icons/*.svg`) | 1.94.0 | ISC | npm `lucide-static` (license: `../icons/LICENSE-lucide.txt`) |
| Plus Jakarta Sans variable, latin (`../fonts`) | 5.3.1 | SIL OFL 1.1 | npm `@fontsource-variable/plus-jakarta-sans` |
| Inter variable, latin (`../fonts`) | 5.3.2 | SIL OFL 1.1 | npm `@fontsource-variable/inter` |
| Literata variable, latin (`../fonts`) | 5.3.1 | SIL OFL 1.1 | npm `@fontsource-variable/literata` |
| daisyUI (`../../css/vendor/daisyui.mjs`, `daisyui-theme.mjs`) | 5.8.3 | MIT | GitHub `saadeghi/daisyui` releases |
| Tailwind CSS standalone CLI (build only, not shipped) | 4.3.5 | MIT | GitHub `tailwindlabs/tailwindcss` releases, SHA-256 pinned in `scripts/build_css.py` |

Only the latin subset of each font is bundled. Add other subsets before supporting non-Latin reading UI text (DESIGN.md open question 4).
