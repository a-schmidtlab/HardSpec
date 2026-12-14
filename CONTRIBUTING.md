# Contributing

Contributions are welcome: experience reports, corrections, new domain variants, template improvements and checker features.

## Before you start

- For anything larger than a fix, open an issue first and describe the problem you want to solve.
- HardSpec aims to stay small. A new artifact or rule should carry a number, an allocation or a check; explain which.
- References to standards must give the exact title and edition. Do not cite section numbers you have not checked.

## Changes to the method (docs, templates, skill)

- Keep docs, templates and skill consistent: a rule described in `docs/` appears in the matching template and skill command.
- Write in English, factual, without marketing language. SI units, decimal point.
- Mermaid diagrams must render on GitHub (simple `flowchart` syntax, quoted labels).
- Relative links only; every link target must exist.

## Changes to the checker

- Standard library only; Python 3.11 or newer (3.10 with `tomli`).
- Add or update tests in `tests/`. The example project must pass without findings; the broken fixture must produce exactly the findings in `tests/fixtures/broken-project/expected-findings.txt`.
- Run:

```sh
python3 -m pytest tests
python3 tools/hardspec_check.py examples/minimal-project
```

## Pull requests

- One topic per pull request, with a short description of the reason.
- Update `CHANGELOG.md` under an "Unreleased" heading.
- By contributing you agree that your contribution is licensed under the MIT License of this repository.
