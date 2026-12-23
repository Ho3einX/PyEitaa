Changelog
=========

1.2.2
-----
- Requests that use an uploaded file (uploadProfilePhoto, sendMedia, uploadMedia, editPhoto) are sent over the same upload connection as the file parts, as the web client does. Fixes `INTERNAL_SERVER_ERROR part key: 0`.

1.2.1
-----
- TLS uses certifi roots; `verify_ssl="auto"` falls back per host when a local certificate store rejects the chain.
- `pyproject.toml` fix for `pip install .` on Windows.
- `examples/live_clock.py`: live clock for profile photo, name and bio.

1.2.0
-----
- TCP mode removed; HTTP transport only.
