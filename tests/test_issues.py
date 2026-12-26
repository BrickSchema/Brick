import sys

import pyshacl
import pytest
from rdflib import Graph, URIRef

sys.path.append("..")
# Keeping import pattern consistent with existing tests
from bricksrc.namespaces import BRICK, SH, OWL, A, TAG  # noqa: E402


def test_issue_719(brick_with_imports):
    """
    Ensure reasoning respects Brick issue #719:
    High/Low Discharge Air Temperature Alarm should be recognized as subclasses
    of Discharge_Air_Temperature_Alarm via equivalence with Supply_Air_Temperature_Alarm.
    """
    g = brick_with_imports

    # High_Discharge_Air_Temperature_Alarm should be a subclass of Discharge_Air_Temperature_Alarm
    res_high = g.query(
        """
        ASK {
            brick:High_Discharge_Air_Temperature_Alarm rdfs:subClassOf brick:Discharge_Air_Temperature_Alarm .
        }
        """
    )
    assert (
        res_high.askAnswer
    ), "High_Discharge_Air_Temperature_Alarm should be a subclass of Discharge_Air_Temperature_Alarm"

    # Low_Discharge_Air_Temperature_Alarm should be a subclass of Discharge_Air_Temperature_Alarm
    res_low = g.query(
        """
        ASK {
            brick:Low_Discharge_Air_Temperature_Alarm rdfs:subClassOf brick:Discharge_Air_Temperature_Alarm .
        }
        """
    )
    assert (
        res_low.askAnswer
    ), "Low_Discharge_Air_Temperature_Alarm should be a subclass of Discharge_Air_Temperature_Alarm"


# Points whose brick:hasQuantity must be accepted: Brick quantities and QUDT
# quantity kinds (which deprecated Brick quantities point users to), on
# brick:Point and on subclasses that carry their own shapes
ISSUE_804_EXAMPLES = """
@prefix brick: <https://brickschema.org/schema/Brick#> .
@prefix qk: <http://qudt.org/vocab/quantitykind/> .
@prefix : <urn:issue804#> .

:point_qudt_kind a brick:Point ;
    brick:hasQuantity qk:Power .

:point_brick_quantity a brick:Point ;
    brick:hasQuantity brick:Volume .

:point_deprecated_replacement a brick:Point ;
    brick:hasQuantity qk:ElectricEnergy .

:sensor_qudt_kind a brick:Power_Sensor ;
    brick:hasQuantity qk:Power .

:setpoint_qudt_kind a brick:Temperature_Setpoint ;
    brick:hasQuantity qk:Temperature .
"""


@pytest.fixture()
def issue_804_shapes(brick):
    """Every property shape in Brick that constrains brick:hasQuantity, on
    whichever class declares it"""
    shapes = Graph()
    for klass, ps in brick.subject_objects(SH.property):
        if (ps, SH.path, BRICK.hasQuantity) in brick:
            shapes.add((klass, A, SH.NodeShape))
            shapes.add((klass, A, OWL.Class))
            shapes.add((klass, SH.property, ps))
            shapes += brick.cbd(ps)
    return shapes


@pytest.fixture()
def issue_804_data(brick_with_imports):
    data = Graph()
    data += brick_with_imports
    data.parse(data=ISSUE_804_EXAMPLES, format="turtle")
    return data


def test_issue_804(issue_804_shapes, issue_804_data):
    """
    Ensure Brick issue #804 stays fixed: no shape may restrict
    brick:hasQuantity to brick:Quantity alone, which rejected QUDT
    quantity kinds.
    """
    examples = Graph().parse(data=ISSUE_804_EXAMPLES, format="turtle")
    points = set(examples.subjects(BRICK.hasQuantity, None))
    assert points, "no examples found"
    # validate the whole graph once: pyshacl's focus_nodes mode skips shapes
    # that only reach a node through a subclass of its type
    _, results, _ = pyshacl.validate(
        issue_804_data, shacl_graph=issue_804_shapes, inference="none"
    )
    failures = set(results.objects(None, SH.focusNode))
    for point in sorted(points):
        assert point not in failures, f"{point} should validate"


def test_issue_835(brick):
    """
    Ensure Brick issue #835 stays fixed:
    Heat_Exchanger_Leaving_Water_Temperature_Sensor must carry Heat and
    Exchanger tags rather than the Ice and Tank tags copied from
    Ice_Tank_Leaving_Water_Temperature_Sensor, and tag inference must match.
    """
    hx_class = BRICK.Heat_Exchanger_Leaving_Water_Temperature_Sensor
    ice_class = BRICK.Ice_Tank_Leaving_Water_Temperature_Sensor

    expected_hx = {
        TAG.Point,
        TAG.Heat,
        TAG.Exchanger,
        TAG.Leaving,
        TAG.Water,
        TAG.Temperature,
        TAG.Sensor,
    }
    hx_tags = set(brick.objects(hx_class, BRICK.hasAssociatedTag))
    ice_tags = set(brick.objects(ice_class, BRICK.hasAssociatedTag))

    assert hx_tags == expected_hx
    assert {TAG.Ice, TAG.Tank}.isdisjoint(hx_tags)
    # Positive control: Ice_Tank sibling retains its Ice and Tank tags
    assert {TAG.Ice, TAG.Tank}.issubset(ice_tags)

    # Check sh:rule tag assertions emitted on the class shape itself
    hx_rule_tags = {
        brick.value(r, SH.object)
        for r in brick.objects(hx_class, SH.rule)
        if brick.value(r, SH.predicate) == BRICK.hasTag
    }
    assert hx_rule_tags == expected_hx

    # Verify TagInferenceRule infers Heat/Exchanger (not Ice/Tank) on instances
    data = Graph()
    data.parse(
        data="""
        @prefix brick: <https://brickschema.org/schema/Brick#> .
        @prefix : <urn:issue835#> .

        :hx_sensor a brick:Heat_Exchanger_Leaving_Water_Temperature_Sensor .
        :ice_sensor a brick:Ice_Tank_Leaving_Water_Temperature_Sensor .
        """,
        format="turtle",
    )
    data += brick
    pyshacl.validate(
        data,
        shacl_graph=brick,
        advanced=True,
        inplace=True,
        inference="none",
    )
    hx_inferred = set(data.objects(URIRef("urn:issue835#hx_sensor"), BRICK.hasTag))
    ice_inferred = set(data.objects(URIRef("urn:issue835#ice_sensor"), BRICK.hasTag))
    assert {TAG.Heat, TAG.Exchanger}.issubset(hx_inferred)
    assert {TAG.Ice, TAG.Tank}.isdisjoint(hx_inferred)
    assert {TAG.Ice, TAG.Tank}.issubset(ice_inferred)
