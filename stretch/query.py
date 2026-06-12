import argparse
import sys
import rdflib

INTENTS = {
    "list authors at NeurIPS": """
        PREFIX : <http://aispire.example.org/publications/>
        SELECT DISTINCT ?author WHERE {
            ?paper :publishedIn :NeurIPS ;
                   :authoredBy ?author .
        }
        ORDER BY ?author
    """,
    "papers per topic": """
        PREFIX : <http://aispire.example.org/publications/>
        SELECT ?topic (COUNT(?paper) AS ?n) WHERE {
            ?paper :topic ?topic .
        } GROUP BY ?topic
        ORDER BY DESC(?n) ?topic
    """,
    "top 5 cited": """
        PREFIX : <http://aispire.example.org/publications/>
        SELECT ?paper ?cc WHERE {
            ?paper :citationCount ?cc .
        } ORDER BY DESC(?cc) ?paper LIMIT 5
    """,
    "any prolific authors": """
        PREFIX : <http://aispire.example.org/publications/>
        ASK {
            SELECT ?author (COUNT(?paper) AS ?count) WHERE {
                ?paper :authoredBy ?author .
            } GROUP BY ?author HAVING(?count > 10)
        }
    """,
    "graph of 2023 papers": """
        PREFIX : <http://aispire.example.org/publications/>
        CONSTRUCT {
            ?paper :authoredBy ?author .
        } WHERE {
            ?paper :year 2023 ;
                   :authoredBy ?author .
        }
    """
}

def format_term(term):
    if isinstance(term, rdflib.URIRef):
        s = str(term)
        if s.startswith("http://aispire.example.org/publications/"):
            return ":" + s.replace("http://aispire.example.org/publications/", "")
    return str(term)

def execute_intent(intent, ttl_file="data/publications.ttl"):
    if intent not in INTENTS:
        supported = "\n  - ".join([""] + list(INTENTS.keys()))
        print(f"Error: Unknown intent '{intent}'.\nSupported intents are:{supported}", file=sys.stderr)
        sys.exit(1)

    query_str = INTENTS[intent]
    
    g = rdflib.Graph()
    g.parse(ttl_file, format="turtle")
    
    results = g.query(query_str)
    
    if results.type == 'SELECT':
        for row in results:
            print("  ".join(format_term(val) for val in row))
    elif results.type == 'ASK':
        print(str(results.askAnswer).lower())
    elif results.type == 'CONSTRUCT':
        for s, p, o in results:
            print(f"{format_term(s)} {format_term(p)} {format_term(o)} .")
    
    return results

def main():
    parser = argparse.ArgumentParser(description="Query the publications dataset using natural language intents.")
    parser.add_argument("intent", help="The natural language intent to execute.")
    args = parser.parse_args()
    
    execute_intent(args.intent)

if __name__ == "__main__":
    main()
