# json-to-csv

Convert a JSON array of objects to CSV from the terminal — zero-dependency Python CLI.

## Install

Requires Python 3.8+. No dependencies to install:

```bash
git clone https://github.com/heyzcx/json-to-csv.git
cd json-to-csv
```

## Usage

```bash
# Convert a file (writes data.csv next to it)
python3 json_to_csv.py data.json

# Choose the output path
python3 json_to_csv.py data.json out.csv

# Pipe through stdin/stdout
cat data.json | python3 json_to_csv.py -

# Pick and order columns
python3 json_to_csv.py data.json --columns id,name,score
```

## Input

A JSON array of objects, or a single object (becomes a one-row table):

```json
[
  {"id": 1, "name": "Alice", "score": 92.5, "tags": ["python", "cli"], "active": true},
  {"id": 2, "name": "Bob", "score": 78.0, "tags": ["go"], "active": false}
]
```

## Output

```csv
id,name,score,tags,active
1,Alice,92.5,"[""python"",""cli""]",true
2,Bob,78.0,"[""go""]",false
```

Notes:

- Columns are the union of all keys, in first-seen order (override with `--columns`).
- Nested lists/dicts are flattened to compact JSON strings; `null` becomes an empty cell.
- Missing keys in a row become empty cells.

## Example

`example.json` in this repo converts to 3 rows × 6 columns:

```bash
python3 json_to_csv.py example.json
```

## License

MIT
