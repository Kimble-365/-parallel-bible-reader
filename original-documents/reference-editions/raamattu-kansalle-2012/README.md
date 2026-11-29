# Raamattu Kansalle (2012), CrossWire FinRK 1.8.3

Acquired 2026-11-29 from https://www.crosswire.org/ftpmirror/pub/sword/packages/rawzip/FinRK.zip .
The original ZIP is retained byte-for-byte. finrk.conf is its exact configuration and rights notice.
FinRK-1.8.3.imp.gz contains the unrendered raw export from SWORD 1.9.0 mod2imp (Revision 3088), compressed without a timestamp. Its expanded SHA-256 is 3b05dbcf0cfe225eb580f53e3153949857f2663cd84d9ea074412aa6fd7ebb95.
Original ZIP SHA-256: 7bfc1525317be3dc4c73bc5b2c6ea7275471a1c5cbfb9d961548906c49ea2c19.

Tool packages: Debian libsword-utils and libsword1.9.0t64 1.9.0+dfsg-7+b2 from the configured authenticated Debian snapshot; extracted locally, no system installation.
SWORD_PATH pointed only to the extracted module directory. Export command: mod2imp FinRK (no render or strip options).

Reproduce runtime data with tools/local/import_rk_20.py --module-zip PATH --imp PATH.
The source module's German reference scheme is retained. Notes and titles stay separate from Scripture text, with safe DOM rendering for divine-name small capitals and italics.
See releases/v2.0/sources/rk2012/PERMISSION.md and PROVENANCE.json for project-specific non-commercial permission, exact counts and pack identities. No Scripture adaptations or pronunciation are generated.
