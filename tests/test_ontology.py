import pytest
import rdflib
from rdflib.namespace import OWL, RDF, SH
from bricksrc.namespaces import BRICK, BSH
from bricksrc.version import BRICK_VERSION

BRICK_ONTOLOGY = rdflib.URIRef(
    "https://brickschema.org/schema/{}/Brick".format(BRICK_VERSION)
)

# predicates that only belong on an ontology header
ONTOLOGY_HEADER_PREDICATES = [
    OWL.imports,
    OWL.versionInfo,
    OWL.versionIRI,
    OWL.priorVersion,
    SH.declare,
]


@pytest.mark.parametrize("build_file", ["Brick.ttl", "Brick-only.ttl"])
def test_only_define_brick_ontology(build_file):
    g = rdflib.Graph()
    g.parse(build_file, format="turtle")
    ontologies = list(g.subjects(RDF.type, OWL.Ontology))
    assert ontologies == [
        BRICK_ONTOLOGY
    ], f"{build_file} should only define the Brick ontology, found {ontologies}"

    # merged ontologies can lose their rdf:type but keep the rest of their
    # header, so also check that no other subject carries header triples
    leftovers = {
        (s, p)
        for p in ONTOLOGY_HEADER_PREDICATES
        for s in g.subjects(p, None)
        if s != BRICK_ONTOLOGY
    }
    assert (
        not leftovers
    ), f"{build_file} has ontology header triples on other subjects: {leftovers}"


def test_quantity_kind_required_unless_children_have_another_quantity_branch(
    brick_with_imports,
):
    g = brick_with_imports
    ex = rdflib.Namespace("urn:example:")
    g.parse(
        data="""
        @prefix brick: <https://brickschema.org/schema/Brick#> .
        @prefix ex: <urn:example:> .
        @prefix qk: <http://qudt.org/vocab/quantitykind/> .
        @prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

        ex:GroupedSensor rdfs:subClassOf brick:Sensor .
        ex:GroupedTemperatureSensor rdfs:subClassOf
            ex:GroupedSensor, brick:Temperature_Sensor ;
            brick:hasQuantity qk:Temperature .

        ex:InvalidQuantityGroup rdfs:subClassOf brick:Sensor ;
            brick:hasQuantity ex:NotAQuantity .
        ex:AnotherGroupedTemperatureSensor rdfs:subClassOf
            ex:InvalidQuantityGroup, brick:Temperature_Sensor ;
            brick:hasQuantity qk:Temperature .

        ex:IncompleteBranch rdfs:subClassOf brick:Sensor .
        ex:CoveredSensor rdfs:subClassOf
            ex:IncompleteBranch, brick:Temperature_Sensor ;
            brick:hasQuantity qk:Temperature .
        ex:UncoveredSensor rdfs:subClassOf ex:IncompleteBranch ;
            brick:hasQuantity qk:Temperature .
        ex:UnqualifiedSensor rdfs:subClassOf brick:Sensor .
        """,
        format="turtle",
    )

    _, report, text = g.validate()
    missing = {
        focus
        for result in report.subjects(SH.resultPath, BRICK.hasQuantity)
        for focus in report.objects(result, SH.focusNode)
        if focus.startswith(ex)
    }
    assert missing == {ex.IncompleteBranch, ex.UnqualifiedSensor}, text
    assert any(
        (result, SH.sourceShape, BSH.hasQuantity) in report
        for result in report.subjects(SH.focusNode, ex.NotAQuantity)
    ), text
