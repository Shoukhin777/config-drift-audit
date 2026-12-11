# config-drift-audit

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Compare JSON configurations and detect added, removed, changed or retyped values without printing their contents.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | Baseline and current JSON files |
| Output | Structural change counts; optional JSON Pointer paths |
| Limits | Not a semantic or vendor-specific configuration validator; paths may disclose sensitive details. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py baseline.json current.json
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#ConfigurationDrift #ConfigurationManagement #Devops #Json #Python #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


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
