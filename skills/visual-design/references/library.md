# Retrieve and reuse a design

Choose a directory for the owner’s private library. Supply it with `--library` each time. A fresh user can try the examples from the skill directory with Python 3.9 or later and no personal profile.

```sh
python scripts/library.py --library examples/library find "compact"
python scripts/library.py --library examples/library get "notebook fold"
python scripts/library.py --library examples/library materialize "field notes" rehearsal/original
```

Copy `examples/library/second-host.html` into `rehearsal/` and open it. A native disclosure opens the pickup instructions. Use Tab and Enter to open it, change the accent to purple, then restore the original green. Compare it with `examples/library/original/index.html`. The summary text comes from the second host. The working implementation comes from the verified original. The example also opens directly from the package.

## Catalog a reference

Start with the JSON structure in `examples/library/entries/field-disclosure.json`. Record a unique ID, recognizable name, aliases, medium, origin or author, source, preview, and liked detail. Attribute a suggested detail to the reviewer until the owner explains what they liked. A link to the creator’s own working demo or scanned page can serve as a preview. State when only a description is available. Keep credentials and account data out of intake.

- A **reference** records what to inspect. Choose it for a Pen with unverified rights. Record `rights: "unknown"` or `"link-only"`, the reason in `rights_note`, and omit `files`. Keep the preview on the creator’s site.
- A **template** records refillable structure. A **module** records a working implementation. For both, record `derived_from`, `defaults`, `adjustments`, and `reset`. Place the verified originals under `source_folder` inside the library. The `files` object maps each relative filename to its SHA-256 digest. Keep required assets, attribution and license files together. Use `private-use` only for a substantiated private grant, or `redistributable` when the recorded terms grant the intended distribution. Review rights and attribution again before release.
- Add a record with `python scripts/library.py --library /path/to/private-library add /path/to/entry.json`. A second add with the same ID preserves the saved entry. To revise a record, edit its identified JSON file in the owner's private workspace and check its source and rights.
- `find` searches names, aliases, origin, medium, kind and liked detail. Use `get` for an exact named request. It returns the saved record even when its original needs recovery. `materialize` checks reuse terms and verifies every file against the recorded digest before returning an original to a new output directory. An absent named match, missing file or changed digest ends the attempt. Report that specific gap and ask for the original or permission to use a clearly identified alternative.

## Recall a choice in scope

Save the owner’s actual selection, example, source and precise scope. Keep the rationale in `reason` with `reason_status` set to `stated`, `inferred`, or `unknown`. Mark the choice itself `confirmed` only when the owner made or confirmed it. `examples/library/preferences/chapter-openers.json` is a synthetic example.

```sh
python scripts/library.py --library /path/to/private-library remember /path/to/choice.json
python scripts/library.py --library /path/to/private-library recall --medium book --scope "field journal"
```

Use stable medium and scope names across requests. Recall returns confirmed choices for that exact pair and includes the reason only when the owner stated it. An inferred rationale needs its own confirmation. An unresolved choice stays open. For a private preference router, pass the selected library into this same lookup. A neutral install starts without the owner’s records.
