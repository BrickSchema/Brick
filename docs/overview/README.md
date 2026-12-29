# Brick Schema at a glance

![Brick Schema overview: Equipment; Points; Context](overview.svg)

Drawn from Brick 1.5.0. Counts include imported terms where the release contains them.

## What is inside

| Layer | Parts |
| --- | --- |
| Equipment | HVAC equipment (182), Electrical equipment (23), Other equipment (138), Systems and collections (54) |
| Points | Sensor (272), Setpoint (242), Command (73), Status (88), Alarm (67) |
| Context | Spaces (118), Events (48), Information (19), Agents (5) |

## Relationships on the map

- HVAC equipment → `hasPoint` → Sensor
- Electrical equipment → `hasPoint` → Sensor
- Other equipment → `hasPoint` → Command
- HVAC equipment → `feeds` → Spaces
- Other equipment → `hasLocation` → Spaces
- Other equipment → `isPartOf` → Systems and collections
- Spaces → `ownedBy` → Agents
- Spaces → `area` → Information
- Events → `leasee` → Agents

## Try a query

This lists the largest class families. It works in any SPARQL 1.1 tool.

```sparql
# The classes with the most direct subclasses: a quick way to see how an ontology is organized.
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT ?children (SAMPLE(STR(?l)) AS ?label) ?class WHERE {
  { SELECT ?class (COUNT(DISTINCT ?child) AS ?children) WHERE {
      ?child rdfs:subClassOf ?class FILTER(isIRI(?class) && isIRI(?child))
    } GROUP BY ?class ORDER BY DESC(?children) LIMIT 12 }
  OPTIONAL { ?class rdfs:label|skos:prefLabel ?l FILTER(LANG(?l) = "" || LANGMATCHES(LANG(?l), "en")) }
} GROUP BY ?class ?children ORDER BY DESC(?children) ?class
```

## Browse the graph

[`webvowl/`](webvowl/) holds a static [WebVOWL](https://github.com/VisualDataWeb/WebVOWL) graph of the main terms. It needs no server code. From the repository root:

```bash
python -m http.server -d docs/overview/webvowl 8000
```

Then open <http://localhost:8000>. It also works as it is on GitHub Pages. WebVOWL keeps its MIT license.
