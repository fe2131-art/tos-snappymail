# SnappyMail for TOS 7 (TerraMaster App Center package)

A TOS 7 **Docker application package** for
[SnappyMail](https://github.com/the-djmaze/snappymail)
— a webmail client — for TerraMaster NAS devices
running TOS 7.0+.

Single container, no external database: settings,
domains and contacts stay in the app data folder.
Packaged from the official SnappyMail container
image, `djmaze/snappymail:v3.3.0` (amd64 + arm64).

## License

SnappyMail is released under the **AGPL-3.0**;
see `upstream-LICENSE.txt`.

## First run

SnappyMail is not a mail server: a separate
IMAP/SMTP server is required, and domains are set
in the admin panel (`?admin`). The admin password
is generated randomly on first start into
`data/_data_/_default_/admin_password.txt` in the
app data folder; change it after login. Mail
credentials pass over plain HTTP: use it only on a
trusted LAN and never expose it to the internet.
The first download is about 93 MB.

## Package contents

The submitted package
(`snappymail-fe2131art.tar.gz`, one per
architecture) contains `config.ini`,
`docker-compose.yml`, `snappymail-fe2131art.lang`
and `snappymail-fe2131art.svg`. Run
`python3 build_packages.py` to rebuild both
architecture archives deterministically into
`dist/`; the rebuild is byte-identical to the
release assets.
