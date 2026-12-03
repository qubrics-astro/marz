# qubrics-marz: the QUBRICS fork of Marz

A fork of [Marz](https://github.com/Samreay/Marz) by Samuel Hinton, the
redshifting tool, with two changes for high-redshift QSOs:

- redshift range up to **z = 6.5** (upstream: 5);
- redshift step buttons move by 0.001 (upstream: 0.0001).

The web app is unchanged otherwise; upstream's documentation is in
[README.md](README.md).

## Install and run

```bash
uv tool install git+https://github.com/qubrics-astro/marz
qubrics-marz                  # opens http://localhost:8080
```

(or `pip install git+https://github.com/qubrics-astro/marz` in any Python
environment). Then drag `Marz_*.fits` files onto the page. Marz runs in the
browser: spectra are never uploaded, and it works offline.
[qubrics-drs](https://github.com/qubrics-astro/qubrics-drs) installs it too
(`qubrics-drs marz`).

## Releases

Versions are git tags (`v1.0.0`, ...); qubrics-drs pins one. To change
the app: edit it at the top of the repository (where GitHub Pages serves it
from), bump `version` in `pyproject.toml` and `__version__` in
`qubrics_marz/__init__.py`, tag, and update the pin in qubrics-drs.

To follow upstream: `git fetch upstream && git rebase upstream/gh-pages`
(remote `upstream` = https://github.com/Samreay/Marz).

## Licence

Marz's modified MIT licence (see the end of [README.md](README.md)),
Copyright (c) 2015 Samuel Hinton; the licence text is shipped with the
package as `qubrics_marz/app/README_UPSTREAM.md`.
