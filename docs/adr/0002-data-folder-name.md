# ADR 0002: Data folder name `Fluteorg`

Status: proposed, needs owner confirmation

PRD section 8 says `Lute/`. The product is named fluteorg, and a separate folder avoids mixing data with an existing Lute 3 install (`Lute3`).

Windows `%APPDATA%\\Fluteorg\\`, macOS `~/Library/Application Support/Fluteorg/`, Linux `~/.local/share/fluteorg/`.

The name is two constants in `desktop/paths.py`; changing it later is a one-line edit, but changing it after release would orphan user data. Decide before the first public build.
