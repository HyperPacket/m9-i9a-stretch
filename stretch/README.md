# Natural Language to SPARQL Dispatcher

A small command-line tool that takes a fixed-vocabulary natural-language intent and dispatches to the matching SPARQL query against the publications dataset.

## How to Run

1. Initialize the virtual environment and install dependencies:

   ```bash
   uv venv .venv
   source .venv/bin/activate
   uv pip install -r requirements.txt
   ```

2. Run the dispatcher with a natural-language intent:
   ```bash
   python query.py "list authors at NeurIPS"
   ```
3. Run the test suite:
   ```bash
   pytest tests/
   ```

## Intent to SPARQL Mapping

| Intent                    | Query Type | SPARQL Query                                                                                                                   |
| ------------------------- | ---------- | ------------------------------------------------------------------------------------------------------------------------------ |
| `list authors at NeurIPS` | SELECT     | `SELECT DISTINCT ?author WHERE { ?paper :publishedIn :NeurIPS ; :authoredBy ?author . } ORDER BY ?author`                      |
| `papers per topic`        | SELECT     | `SELECT ?topic (COUNT(?paper) AS ?n) WHERE { ?paper :topic ?topic . } GROUP BY ?topic ORDER BY DESC(?n) ?topic`                |
| `top 5 cited`             | SELECT     | `SELECT ?paper ?cc WHERE { ?paper :citationCount ?cc . } ORDER BY DESC(?cc) ?paper LIMIT 5`                                    |
| `any prolific authors`    | ASK        | `ASK { SELECT ?author (COUNT(?paper) AS ?count) WHERE { ?paper :authoredBy ?author . } GROUP BY ?author HAVING(?count > 10) }` |
| `graph of 2023 papers`    | CONSTRUCT  | `CONSTRUCT { ?paper :authoredBy ?author . } WHERE { ?paper :year 2023 ; :authoredBy ?author . }`                               |

_Note: All queries use the prefix `PREFIX : <http://aispire.example.org/publications/>`._

## Design Notes

- **Direct local query**: The script uses `rdflib` to parse `data/publications.ttl` locally in memory for each run. This approach means you don't have to start up the Fuseki Docker container. It's perfectly viable for a small static graph and enables instant feedback on the CLI without managing external services.
- **Prefix stripping**: The `query.py` script formats IRIs matching the default `aispire` namespace down to standard prefix notation (e.g., `:author000`) before printing, producing clean outputs matching typical integration patterns.
