Contributing to PyEitaa
=======================

Thanks for helping. A few notes keep things smooth:

- Open an issue first for larger changes, so the approach can be agreed on.
- Keep pull requests focused on one change.
- Run the offline tests before opening a pull request:

      PYTHONPATH=. python tests/test_offline.py
      PYTHONPATH=. python tests/test_upload_routing.py

- Generated TL code lives in `pyeitaa/tl`; change the schema or `codegen` instead of editing it by hand.
- Never commit session files (`*.session`) or tokens.
