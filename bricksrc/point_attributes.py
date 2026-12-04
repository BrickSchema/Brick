"""
Concepts used by the point attribute annotations that are being added to
Brick point classes ahead of Brick 2.0. The annotations themselves live on the
point classes in alarm.py, command.py, parameter.py, sensor.py, setpoint.py and
status.py; they were copied from bricksrc/points.csv, which records the full
Brick 2.0 point attribute table.

Each dictionary is a SKOS concept hierarchy; the concepts are instances of
the class named in generate_brick.py (Phenomenon, Process, Mode,
EnumerationKind).
"""

from .namespaces import SKOS

# values of brick:ofProcess
# TODO(Brick 2.0): points.csv also uses the economizer control strategies
# Differential_Enthalpy, Differential_Temperature, Fixed_Enthalpy and
# Fixed_Temperature as processes; brick:Differential_Temperature already names
# a 1.x quantity, so these are left out until 2.0.
processes = {
    "Heating": {
        SKOS.narrower: {
            "Preheat": {},
            "Reheat": {},
        },
    },
    "Cooling": {},
    "Humidification": {},
    "Dehumidification": {},
    "Run": {},
    "Acceleration": {},
    "Deceleration": {},
    "Power_Cycle": {},
}

# values of brick:hasPhenomenon: things a point observes that are not
# substances. In Brick 2.0, Phenomenon is expected to become the supertype of
# Substance.
phenomena = {
    "Solar": {},
    "Wind": {},
    "Fire": {},
}

# values of brick:inMode
modes = {
    "Occupied": {},
    "Unoccupied": {},
}

# values of brick:hasEnumeration
# TODO(Brick 2.0): enumerate the members of each EnumerationKind
enumeration_kinds = {
    "EnumerationKind-Air_Conditioning_Mode": {},
    "EnumerationKind-Automatic_Mode": {},
    "EnumerationKind-Availability": {},
    "EnumerationKind-Forward_Reverse": {},
    "EnumerationKind-Maintenance_Mode": {},
    "EnumerationKind-Manual_Auto": {},
    "EnumerationKind-Mode": {},
    "EnumerationKind-Motion": {},
    "EnumerationKind-Occupancy": {},
    "EnumerationKind-Off": {},
    "EnumerationKind-On": {},
    "EnumerationKind-On_Off": {},
    "EnumerationKind-Open_Close": {},
    "EnumerationKind-Operating_Mode": {},
    "EnumerationKind-Shutdown": {},
    "EnumerationKind-Speed_Mode": {},
    "EnumerationKind-Stage": {},
    "EnumerationKind-Start_Stop": {},
}
