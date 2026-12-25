# Building the wiki

For developers. Teachers start with the [README](README.md).

| Path | What |
|---|---|
| `lehrplan-wiki/` | the deliverable: content, three skills, README for teachers and agent. Works with any agent that reads files (`AGENTS.md`); also a valid Claude plugin |
| `output/lehrplan-wiki.zip` | the same folder packed, for teachers to upload |
| `build_wiki.py` | rewrites `lehrplan-wiki/wiki/` from the source wiki; README and skills are edited by hand |
| `pack.sh` | makes the ZIP |

```sh
uv run --script build_wiki.py ../lp-plus-llm-wiki   # after the source wiki changed
./pack.sh                                           # raise the version in plugin.json first
```

`build_wiki.py` needs the source wiki, which is not part of this repository.

The ZIP is not committed. Attach `output/lehrplan-wiki.zip` to a GitHub release under exactly
this name: the download link in the README points to the latest release.

An installed plugin loads the skills but not the README, so rules that must always hold
(privacy, plain language) are in the skills as well.

**Rights** ([terms of use](https://www.lehrplanplus.bayern.de/seite/nutzungsbedingungen), read 2026-12-25):
curriculum texts are not protected by copyright. Everything else on the site may be used
non-commercially with the ISB named as source, unless third-party rights are affected. The terms
do not mention republishing. Material descriptions, PDF texts (partly by third parties) and the
glossary are therefore left out.
