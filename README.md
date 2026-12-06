# RepoLens

A checklist-style command-line tool for inspecting basic repository hygiene signals.

## Checks
- README
- License file
- `.gitignore`
- Tests directory
- GitHub Actions workflow directory

## Run
```bash
python -m repolens.cli /path/to/repository
```

## Test
```bash
python -m unittest discover -s tests -v
```

The output is a checklist, not a quality or security score. A repository can be well-maintained while intentionally omitting one of these files.
