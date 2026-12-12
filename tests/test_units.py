from rdflib import Literal, Namespace
import re
import brickschema
from collections import defaultdict
import warnings
import sys

sys.path.append("..")
from bricksrc.namespaces import A, BRICK, OWL, QUDT, QUDTQK, SKOS, UNIT  # noqa: E402

BLDG = Namespace("https://brickschema.org/schema/ExampleBuilding#")


def test_quantity_has_one_quantitykind(brick_with_imports):
    """
    In the current implementation, using brick:hasQUDTReference to align Quantity
    with QUDT QuantityKinds, we need to make sure that  a Brick Quantity
    does not end up with more than 1 QuantityKind
    """
    g = brick_with_imports
    g.compile()
    quantity_qk = g.query(
        "SELECT ?quantity ?kind WHERE {\
            ?quantity   a   brick:Quantity .\
            ?quantity   brick:hasQUDTReference ?kind }"
    )
    assert len(quantity_qk) > 0
    seen = defaultdict(list)
    for quant, quantkind in quantity_qk:
        if quant == quantkind:
            continue
        if "Brick" in quant and "qudt" in quantkind:
            seen[quant].append(quantkind)
    for quant, kindlist in seen.items():
        assert (
            len(kindlist) == 1
        ), f"Quantity {quant} has more than one associated QuantityKind! {kindlist}"


def test_instances_measure_correct_units(brick_with_imports):
    """
    Ensures that, for every (Class, Quantity, Unit) where the Unit is applicable
    to the Quantity of that Class, we can create an instance of the Class with
    that Unit and it is recognized as having an applicable unit for at least one
    quantity of the class. Also guards that we created one instance per source row.
    """

    g = brick_with_imports

    classes_with_quantities = g.query(
        "SELECT distinct ?class ?quantity ?unit WHERE { \
             ?class rdfs:subClassOf* brick:Point .\
             ?class brick:hasQuantity ?quantity .\
             ?quantity qudt:applicableUnit ?unit . \
             FILTER NOT EXISTS { ?class brick:aliasOf ?alias } \
             FILTER NOT EXISTS { ?class owl:deprecated ?_d } \
             FILTER NOT EXISTS { ?quantity owl:deprecated ?_dq } }"
    )

    triples = []
    for brickclass, quantity, unit in classes_with_quantities:
        class_name = re.split("/|#", brickclass)[-1]
        quantity_name = re.split("/|#", quantity)[-1]
        unit_name = re.split("/|#", unit)[-1]
        instance = BLDG[f"Instance_of_{class_name}_{quantity_name}_{unit_name}"]
        triples.append((instance, A, brickclass))
        triples.append((instance, BRICK.hasUnit, unit))

    if triples:
        g.add(*triples)
    g.compile()

    # Each created instance should be countable via the applicability join.
    instances = g.query(
        "SELECT DISTINCT ?inst WHERE { \
             ?inst rdf:type/rdfs:subClassOf* ?klass . \
             ?klass brick:hasQuantity ?quantity . \
             ?inst brick:hasUnit ?unit . \
             ?quantity qudt:applicableUnit ?unit . \
             FILTER NOT EXISTS { ?klass brick:aliasOf ?alias } \
             FILTER NOT EXISTS { ?klass owl:deprecated ?_d } \
             FILTER NOT EXISTS { ?quantity owl:deprecated ?_dq } }"
    )
    assert len(instances) == len(classes_with_quantities)

    # There should be no instance whose unit is not applicable to any quantity of its class.
    mismatches = list(
        g.query(
            "SELECT DISTINCT ?inst ?klass ?unit WHERE { \
                 ?inst a ?klass ; \
                       brick:hasUnit ?unit . \
                 ?klass rdfs:subClassOf* brick:Point . \
                 FILTER NOT EXISTS { \
                   ?klass rdfs:subClassOf* ?k . \
                   ?k brick:hasQuantity ?q . \
                   ?q qudt:applicableUnit ?unit . \
                 } \
                 FILTER NOT EXISTS { ?klass brick:aliasOf ?alias } \
                 FILTER NOT EXISTS { ?klass owl:deprecated ?_d } \
            }"
        )
    )
    assert (
        len(mismatches) == 0
    ), f"Found {len(mismatches)} instances with non-applicable units, e.g. {mismatches[:5]}"


def test_quantity_units(brick_with_imports):
    g = brick_with_imports
    g.bind("qudt", QUDT)
    g.compile()

    # test the definitions by making sure that some quantities have applicable
    # units
    quantities_with_units = g.query(
        "SELECT ?q WHERE { \
             ?q rdf:type brick:Quantity .\
             ?q qudt:applicableUnit ?unit}"
    )
    assert len(quantities_with_units) > 0


def test_all_quantities_have_units(brick_with_imports):
    g = brick_with_imports
    g.compile()

    # test the definitions by making sure that some quantities have applicable
    # units
    quantities_without_units = list(
        g.query(
            "SELECT ?q WHERE { \
             ?q rdf:type brick:Quantity .\
             FILTER NOT EXISTS {?q qudt:applicableUnit ?unit} }"
        )
    )
    if len(quantities_without_units) > 0:
        warnings.warn(
            f"The following quantities do not have associated units: {quantities_without_units}"
        )


def test_occupancy_count_uses_qudt_population(brick_with_imports):
    g = brick_with_imports
    assert set(g.objects(BRICK.Occupancy_Count_Sensor, BRICK.hasQuantity)) == {
        QUDTQK.Population
    }
    units = set(g.objects(QUDTQK.Population, QUDT.applicableUnit))
    assert {UNIT.NUM, UNIT.COUNT, UNIT.INDIV, UNIT.KiloINDIV, UNIT.MegaINDIV} <= units
    assert units == set(g.objects(BRICK.Occupancy_Count, QUDT.applicableUnit))
    assert (BRICK.Occupancy_Count, BRICK.isReplacedBy, QUDTQK.Population) in g
    assert (BRICK.Occupancy_Count, OWL.deprecated, Literal(True)) in g


def test_speed_and_volume_quantity_replacements(brick_with_imports):
    g = brick_with_imports
    expected_speed_kinds = {
        QUDTQK.Speed,
        QUDTQK.LinearVelocity,
        QUDTQK.AngularVelocity,
        QUDTQK.RotationalFrequency,
    }
    assert set(g.objects(BRICK.Speed_Sensor, BRICK.hasQuantity)) == expected_speed_kinds
    assert set(g.objects(BRICK.Speed, BRICK.isReplacedBy)) == expected_speed_kinds
    for quantity, replacement in {
        BRICK.Linear_Speed: QUDTQK.LinearVelocity,
        BRICK.Rotational_Speed: QUDTQK.AngularVelocity,
        BRICK.Volume: QUDTQK.Volume,
    }.items():
        assert (quantity, OWL.deprecated, Literal(True)) in g
        assert (quantity, BRICK.isReplacedBy, replacement) in g
        assert set(g.objects(quantity, QUDT.hasDimensionVector)) == set(
            g.objects(replacement, QUDT.hasDimensionVector)
        )
        assert set(g.objects(quantity, QUDT.applicableUnit)) == set(
            g.objects(replacement, QUDT.applicableUnit)
        )
    assert {UNIT.BFT, UNIT["KiloM-PER-HR"], UNIT["RAD-PER-SEC"]} <= set(
        g.objects(BRICK.Speed, QUDT.applicableUnit)
    )


def test_issue_758_point_quantity_updates(brick_with_imports):
    g = brick_with_imports
    expected = {
        BRICK.Solar_Zenith_Angle_Sensor: QUDTQK.ZenithAngle,
        BRICK.Electric_Energy_Sensor: QUDTQK.ElectricEnergy,
        BRICK.Apparent_Energy_Sensor: QUDTQK.ApparentEnergy,
        BRICK.Reactive_Energy_Sensor: QUDTQK.ReactiveEnergy,
        BRICK.Thermal_Power_Sensor: QUDTQK.ThermalPower,
        BRICK.Heating_Thermal_Power_Sensor: QUDTQK.ThermalPower,
        BRICK.Current_Imbalance_Sensor: QUDTQK.ElectricCurrentImbalance,
        BRICK.Voltage_Imbalance_Sensor: QUDTQK.VoltageImbalance,
        BRICK.Air_Grains_Sensor: QUDTQK.SpecificHumidity,
        BRICK.Radon_Concentration_Sensor: BRICK.Radon_Concentration,
        BRICK.Water_Level_Sensor: QUDTQK.LiquidLevel,
        BRICK.Deionised_Water_Level_Sensor: QUDTQK.LiquidLevel,
        BRICK.Collection_Basin_Water_Level_Sensor: QUDTQK.LiquidLevel,
        BRICK.Refrigerant_Level_Sensor: QUDTQK.LiquidLevel,
        BRICK.Tint_Command: QUDTQK.Transmittance,
        BRICK.Tint_Status: QUDTQK.Transmittance,
        BRICK.Air_Wet_Bulb_Temperature_Sensor: QUDTQK.WetBulbTemperature,
        BRICK.Outside_Air_Wet_Bulb_Temperature_Sensor: QUDTQK.WetBulbTemperature,
        BRICK.Conductivity_Sensor: QUDTQK.ElectricConductivity,
        BRICK.Deionised_Water_Conductivity_Sensor: QUDTQK.ElectricConductivity,
        BRICK.Rate_Of_Change_Of_Frequency_Sensor: QUDTQK.RateOfChangeOfFrequency,
        BRICK.Capacity_Sensor: QUDTQK.DimensionlessRatio,
    }

    for klass, quantity in expected.items():
        assert (klass, BRICK.hasQuantity, quantity) in g

    expected_units = {
        BRICK.Radon_Concentration: UNIT["PicoCI-PER-L"],
        QUDTQK.SpecificHumidity: UNIT["GRAIN-PER-LB_M"],
        QUDTQK.ElectricCurrentImbalance: UNIT.PERCENT,
        QUDTQK.VoltageImbalance: UNIT.PERCENT,
        QUDTQK.ApparentEnergy: UNIT["KiloVA-HR"],
        QUDTQK.LiquidLevel: UNIT.M,
        QUDTQK.WetBulbTemperature: UNIT.DEG_C,
        QUDTQK.ElectricConductivity: UNIT["MicroS-PER-CentiM"],
        QUDTQK.RateOfChangeOfFrequency: UNIT["HZ-PER-SEC"],
        QUDTQK.AmountOfCloudCover: UNIT.OKTA,
    }

    for quantity, unit in expected_units.items():
        assert (quantity, QUDT.applicableUnit, unit) in g

    replaced_quantities = {
        BRICK.Dry_Bulb_Temperature: QUDTQK.DryBulbTemperature,
        BRICK.Wet_Bulb_Temperature: QUDTQK.WetBulbTemperature,
        BRICK.Cloudage: QUDTQK.AmountOfCloudCover,
    }

    for quantity, replacement in replaced_quantities.items():
        assert (quantity, BRICK.isReplacedBy, replacement) in g
        assert (quantity, QUDT.applicableUnit, None) not in g
    assert (
        BRICK.Differential_Dry_Bulb_Temperature,
        SKOS.broader,
        QUDTQK.DryBulbTemperature,
    ) in g


# Deleting this test because it requires RDFS semantics, which we are no longer
# using.
# def test_points_hierarchy_units(brick_with_imports):
#     g = brick_with_imports
#     qstr = """
# SELECT ?class (GROUP_CONCAT(?class_unit) as ?class_units) ?parent (GROUP_CONCAT(?parent_unit) AS ?parent_units) WHERE {
#   ?class brick:hasQuantity ?class_quantity.
#   ?class_quantity qudt:applicableUnit ?class_unit.
#
#   ?class rdfs:subClassOf ?parent.
#
#   ?parent brick:hasQuantity ?parent_quantity.
#   ?parent_quantity qudt:applicableUnit ?parent_unit.
# } GROUP BY ?class ?parent
#     """
#
#     unfound_units = defaultdict(dict)
#     for row in g.query(qstr):
#         curr_units = set([unit.split("/")[-1] for unit in row[1].split()])
#         parent_units = set([unit.split("/")[-1] for unit in row[3].split()])
#         if not curr_units.issubset(parent_units):
#             print('---'*30)
#             print(f"{row[0]} with parent {row[2]}")
#             print(f"{curr_units=}")
#             print(f"{parent_units=}")
#             klass = row[0].split("#")[-1]
#             parent = row[2].split("#")[-1]
#             unfound_units[parent][klass] = curr_units - parent_units
#     assert not dict(unfound_units)
