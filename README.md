# config-drift-audit

Created and owned by Shoukhin.

Offline structural JSON configuration drift detection with value-free reports and optional path disclosure.

## Usage (Python 3.10+)

```sh
python tool.py baseline.json current.json
python tool.py baseline.json current.json --paths
```

Compare two JSON files locally. Default reports contain only counts of additions, removals, value changes and type changes. With --paths the report includes JSON Pointer locations; these may themselves be sensitive and must be reviewed before sharing. Lists are compared by index, additions/removals are counted by subtree, object ordering is ignored, and numbers of different JSON-decoder types are treated as type changes. Duplicate object keys and nonfinite numbers are rejected. Never upload live configurations. The exit code is 0 for equality, 1 for drift, and 2 for malformed input.

Run tests: `python -m unittest -v`.

## License
MIT. See LICENSE.
