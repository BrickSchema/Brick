from rdflib import Namespace
from rdflib.namespace import RDF, RDFS

from bricksrc.namespaces import BRICK, REC


def test_deprecation(brick_with_imports):
    """
    Test deprecation of old Brick elements
    """
    g = brick_with_imports
    EX = Namespace("urn:ex#")
    g.bind("ex", EX)
    g.parse(
        data="""
    @prefix brick: <https://brickschema.org/schema/Brick#> .
    @prefix ex: <urn:ex#> .
    ex:fan a brick:Fresh_Air_Fan .
    """,
        format="turtle",
    )
    g.compile()

    rows = list(g.query("SELECT ?dep WHERE { ?dep owl:deprecated true }"))
    assert len(rows) > 1, "Should infer OWL deprecation notice"

    rows = list(g.query("SELECT ?fan WHERE { ?fan a brick:Outside_Fan }"))
    assert len(rows) == 1, "Outside fan should exist because of mitigation rule"

    valid, repG, report = g.validate()
    assert valid, report

    res = repG.query(
        """SELECT ?node WHERE {
        ?res a sh:ValidationResult .
        ?res sh:focusNode ?node .
        ?res sh:resultSeverity sh:Warning .
        ?res sh:value <urn:ex#fan> .
    }"""
    )
    assert len(set(res)) == 1, "Should have a warning for deprecation"


def test_freezer_location_compatibility(brick_with_imports):
    """Check that adding freezer equipment keeps legacy location models valid.

    A freezer unit is equipment and can use a space typed as the deprecated
    brick:Freezer as its location. Compilation must still infer rec:Room for
    that space through the existing deprecation rule. New walk-in storage
    spaces can use rec:Storage directly, as shown in the freezer example.
    """
    g = brick_with_imports
    ex = Namespace("urn:example:freezer#")
    g.add((ex.LegacyFreezer, RDF.type, BRICK.Freezer))
    g.add((ex.FreezerUnit, RDF.type, BRICK.Freezer_Equipment))
    g.add((ex.FreezerUnit, BRICK.hasLocation, ex.LegacyFreezer))
    g.compile()

    assert BRICK.Equipment in g.transitive_objects(
        BRICK.Freezer_Equipment, RDFS.subClassOf
    )
    assert (ex.LegacyFreezer, RDF.type, REC.Room) in g
    valid, _, report = g.validate()
    assert valid, report
