from rdflib import Literal, Namespace

from bricksrc.namespaces import A, BRICK, OWL, RDFS, SH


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


def test_split_deprecated_class_requires_replacement_selection(brick_with_imports):
    g = brick_with_imports
    ex = Namespace("urn:ex#")
    g.add((ex.LegacyFan, A, OWL.Class))
    g.add((ex.LegacyFan, RDFS.subClassOf, BRICK.Fan))
    g.add((ex.LegacyFan, OWL.deprecated, Literal(True)))
    g.add((ex.LegacyFan, BRICK.deprecatedInVersion, Literal("1.6.0")))
    g.add((ex.LegacyFan, BRICK.isReplacedBy, BRICK.Outside_Fan))
    g.add((ex.LegacyFan, BRICK.isReplacedBy, BRICK.Return_Fan))
    g.add((ex.fan, A, ex.LegacyFan))

    g.compile()
    assert (ex.fan, A, ex.LegacyFan) in g
    assert (ex.fan, A, BRICK.Outside_Fan) not in g
    assert (ex.fan, A, BRICK.Return_Fan) not in g

    valid, report_graph, report = g.validate()
    assert valid, report
    warnings = [
        result
        for result in report_graph.subjects(SH.focusNode, ex.fan)
        if (result, SH.resultSeverity, SH.Warning) in report_graph
    ]
    assert len(warnings) == 1
    assert "select a replacement" in report
