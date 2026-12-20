# fluteorg

fluteorg is a desktop app for learning languages by reading. Install it, double-click it, start reading. No terminal, no Python, no setup.

fluteorg is a derivative of [Lute v3](https://github.com/LuteOrg/lute-v3) by Jeff Zohrab and contributors (MIT license). The reading engine is Lute; fluteorg adds the desktop shell (`desktop/`), packaging (`packaging/`) and a new design. See `PRD.md`, `CLAUDE.md` and `docs/DESIGN.md`.

Developers: `pip install -e .[dev] pywebview pyinstaller`, then `invoke desktop-test`, `invoke desktop-start`, `invoke desktop-build`.
Note: `lute/db/language_defs` is a git submodule; clone with `--recurse-submodules`.

---

# Upstream README (Lute v3)


[![tests](https://github.com/jzohrab/lute_v3/actions/workflows/ci.yml/badge.svg?branch=master)](https://github.com/jzohrab/lute_v3/actions/workflows/ci.yml?query=branch%3Amaster)
[![code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![linting: pylint](https://img.shields.io/badge/linting-pylint-yellowgreen)](https://github.com/pylint-dev/pylint)
[![coverage](https://img.shields.io/endpoint?url=https://gist.githubusercontent.com/jzohrab/a15001ec2ff889f7be0b553df9881566/raw/covbadge.json)](https://github.com/jzohrab/lute_v3/actions/workflows/ci.yml?query=branch%3Amaster)
[![Discord Server](https://badgen.net/badge/icon/discord?icon=discord&label)](https://discord.gg/CzFUQP5m8u)


This repo contains the source code for Lute (Learning Using Texts) v3, a Python/Flask tool for learning foreign languages through reading.

To learn more about Lute v3, or to install it for your own use and study, please see the [Lute v3 manual](https://luteorg.github.io/lute-manual/).

![Lute v3 demo](https://luteorg.github.io/lute-manual/assets/intro.gif)

# Getting Started

## Users

See the [Lute v3 manual](https://luteorg.github.io/lute-manual/).  Hop onto the [Discord](https://discord.gg/CzFUQP5m8u) too.

## Developing

For more information on building and developing, please see [Development](../../wiki/Development).

## Contributing

If you'd like to contribute code to Lute (hooray!), check out the [Contribution Guidelines](../../wiki/Contributing).  And with every repo star, an angel gets its wings.

# License

Lute uses the MIT license: [LICENSE](./LICENSE.txt)
