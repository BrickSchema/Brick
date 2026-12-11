from rdflib import Literal
from .namespaces import BRICK, TAG, OWL, RDFS, QUDT, QUDTQK
from .quantities import (
    LINEAR_SPEED_QUANTITY_KINDS,
    ROTATIONAL_SPEED_QUANTITY_KINDS,
    SPEED_QUANTITY_KINDS,
)

sensor_definitions = {
    "Sensor": {
        RDFS.seeAlso: Literal(
            "https://xp20.ashrae.org/terminology/index.php?term=Sensor"
        ),
        "tags": [TAG.Point, TAG.Sensor],
        "subclasses": {
            # intermediate classes introduced by the Brick 2.0 point attribute work
            "Average_Sensor": {
                "tags": [TAG.Point, TAG.Average, TAG.Sensor],
            },
            "Average_Demand_Sensor": {
                "tags": [TAG.Point, TAG.Average, TAG.Demand, TAG.Sensor],
                "parents": [BRICK.Demand_Sensor, BRICK.Average_Sensor],
                BRICK.hasQuantity: QUDTQK.Power,
            },
            "Adjust_Sensor": {
                BRICK.hasQuantity: QUDTQK.DimensionlessRatio,
                "tags": [TAG.Point, TAG.Sensor, TAG.Adjust],
                "subclasses": {
                    "Warm_Cool_Adjust_Sensor": {
                        BRICK.hasQuantity: BRICK.Differential_Temperature,
                        "tags": [TAG.Point, TAG.Sensor, TAG.Adjust, TAG.Warm, TAG.Cool],
                    },
                    "Temperature_Adjust_Sensor": {
                        BRICK.hasQuantity: BRICK.Differential_Temperature,
                        "tags": [TAG.Point, TAG.Sensor, TAG.Adjust, TAG.Temperature],
                    },
                },
            },
            "Air_Quality_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Air, TAG.Quality],
                BRICK.hasQuantity: QUDTQK.DimensionlessRatio,
                "subclasses": {
                    "Ammonia_Sensor": {
                        BRICK.ofConstituent: BRICK.Ammonia,
                        "tags": [TAG.Point, TAG.Ammonia, TAG.Sensor],
                        BRICK.hasQuantity: [
                            BRICK.Ammonia_Concentration,
                            QUDTQK.AmountOfSubstanceFraction,
                        ],
                        BRICK.hasSubstance: BRICK.Air,
                    },
                    "CO_Sensor": {
                        BRICK.ofConstituent: BRICK.CO,
                        "tags": [TAG.Point, TAG.Sensor, TAG.CO],
                        BRICK.hasQuantity: [
                            BRICK.CO_Concentration,
                            QUDTQK.AmountOfSubstanceFraction,
                        ],
                        BRICK.hasSubstance: BRICK.Air,
                        "subclasses": {
                            "CO_Level_Sensor": {
                                BRICK.hasSubstance: BRICK.Air,
                                BRICK.ofConstituent: BRICK.CO,
                                BRICK.hasQuantity: [
                                    BRICK.CO_Concentration,
                                    QUDTQK.AmountOfSubstanceFraction,
                                ],
                                "tags": [TAG.Point, TAG.CO, TAG.Level, TAG.Sensor],
                            },
                            "CO_Differential_Sensor": {
                                BRICK.ofConstituent: BRICK.CO,
                                BRICK.isDifferential: Literal(True),
                                BRICK.hasQuantity: [
                                    BRICK.Differential_CO_Concentration,
                                    QUDTQK.AmountOfSubstanceFraction,
                                ],
                                BRICK.hasSubstance: BRICK.Air,
                                "tags": [
                                    TAG.Point,
                                    TAG.CO,
                                    TAG.Differential,
                                    TAG.Sensor,
                                ],
                            },
                            "Outside_Air_CO_Sensor": {
                                BRICK.ofConstituent: BRICK.CO,
                                BRICK.hasQuantity: [
                                    BRICK.CO_Concentration,
                                    QUDTQK.AmountOfSubstanceFraction,
                                ],
                                BRICK.hasSubstance: BRICK.Outside_Air,
                                "tags": [
                                    TAG.Point,
                                    TAG.Outside,
                                    TAG.Air,
                                    TAG.CO,
                                    TAG.Sensor,
                                ],
                            },
                            "Return_Air_CO_Sensor": {
                                BRICK.ofConstituent: BRICK.CO,
                                BRICK.hasQuantity: [
                                    BRICK.CO_Concentration,
                                    QUDTQK.AmountOfSubstanceFraction,
                                ],
                                BRICK.hasSubstance: BRICK.Return_Air,
                                "tags": [
                                    TAG.Point,
                                    TAG.Return,
                                    TAG.Air,
                                    TAG.CO,
                                    TAG.Sensor,
                                ],
                            },
                        },
                    },
                    "CO2_Sensor": {
                        BRICK.ofConstituent: BRICK.CO2,
                        "tags": [TAG.Point, TAG.Sensor, TAG.CO2],
                        BRICK.hasQuantity: [
                            BRICK.CO2_Concentration,
                            QUDTQK.AmountOfSubstanceFraction,
                        ],
                        BRICK.hasSubstance: BRICK.Air,
                        "subclasses": {
                            "CO2_Differential_Sensor": {
                                BRICK.ofConstituent: BRICK.CO2,
                                BRICK.isDifferential: Literal(True),
                                BRICK.hasQuantity: [
                                    BRICK.Differential_CO2_Concentration,
                                    QUDTQK.AmountOfSubstanceFraction,
                                ],
                                BRICK.hasSubstance: BRICK.Air,
                                "tags": [
                                    TAG.Point,
                                    TAG.CO2,
                                    TAG.Differential,
                                    TAG.Sensor,
                                ],
                            },
                            "CO2_Level_Sensor": {
                                BRICK.ofConstituent: BRICK.CO2,
                                BRICK.hasQuantity: [
                                    BRICK.CO2_Concentration,
                                    QUDTQK.AmountOfSubstanceFraction,
                                ],
                                BRICK.hasSubstance: BRICK.Air,
                                "tags": [TAG.Point, TAG.CO2, TAG.Level, TAG.Sensor],
                                "subclasses": {
                                    "Zone_CO2_Level_Sensor": {
                                        BRICK.ofConstituent: BRICK.CO2,
                                        BRICK.hasQuantity: [
                                            BRICK.CO2_Concentration,
                                            QUDTQK.AmountOfSubstanceFraction,
                                        ],
                                        BRICK.hasSubstance: [BRICK.Air, BRICK.Zone_Air],
                                        "tags": [
                                            TAG.Point,
                                            TAG.CO2,
                                            TAG.Level,
                                            TAG.Sensor,
                                            TAG.Zone,
                                        ],
                                    },
                                },
                            },
                            "Outside_Air_CO2_Sensor": {
                                BRICK.ofConstituent: BRICK.CO2,
                                "tags": [
                                    TAG.Point,
                                    TAG.Outside,
                                    TAG.Air,
                                    TAG.CO2,
                                    TAG.Sensor,
                                ],
                                BRICK.hasQuantity: [
                                    BRICK.CO2_Concentration,
                                    QUDTQK.AmountOfSubstanceFraction,
                                ],
                                BRICK.hasSubstance: BRICK.Outside_Air,
                            },
                            "Return_Air_CO2_Sensor": {
                                BRICK.ofConstituent: BRICK.CO2,
                                "tags": [
                                    TAG.Point,
                                    TAG.Return,
                                    TAG.Air,
                                    TAG.CO2,
                                    TAG.Sensor,
                                ],
                                BRICK.hasQuantity: [
                                    BRICK.CO2_Concentration,
                                    QUDTQK.AmountOfSubstanceFraction,
                                ],
                                BRICK.hasSubstance: BRICK.Return_Air,
                            },
                        },
                    },
                    "NO2_Level_Sensor": {
                        BRICK.ofConstituent: BRICK.NO2,
                        "tags": [TAG.Point, TAG.Sensor, TAG.Level, TAG.NO2],
                        BRICK.hasQuantity: [
                            BRICK.NO2_Concentration,
                            QUDTQK.MassDensity,
                        ],
                        BRICK.hasSubstance: BRICK.Air,
                    },
                    "Formaldehyde_Level_Sensor": {
                        BRICK.ofConstituent: BRICK.Formaldehyde,
                        "tags": [TAG.Point, TAG.Sensor, TAG.Level, TAG.Formaldehyde],
                        BRICK.hasSubstance: BRICK.Air,
                        BRICK.hasQuantity: [
                            BRICK.Formaldehyde_Concentration,
                            QUDTQK.MassDensity,
                        ],
                    },
                    "Ozone_Level_Sensor": {
                        BRICK.ofConstituent: BRICK.Ozone,
                        "tags": [TAG.Point, TAG.Sensor, TAG.Level, TAG.Ozone],
                        BRICK.hasSubstance: BRICK.Air,
                        BRICK.hasQuantity: [
                            BRICK.Ozone_Concentration,
                            QUDTQK.MassDensity,
                        ],
                    },
                    "Methane_Level_Sensor": {
                        BRICK.ofConstituent: BRICK.Methane,
                        "tags": [TAG.Point, TAG.Sensor, TAG.Level, TAG.Methane],
                        BRICK.hasSubstance: BRICK.Air,
                        BRICK.hasQuantity: [
                            BRICK.Methane_Concentration,
                            QUDTQK.AmountOfSubstanceFraction,
                        ],
                    },
                    "Radon_Concentration_Sensor": {
                        BRICK.ofConstituent: BRICK.Radon,
                        "tags": [
                            TAG.Point,
                            TAG.Sensor,
                            TAG.Radon,
                            TAG.Concentration,
                        ],
                        BRICK.hasSubstance: BRICK.Air,
                        BRICK.hasQuantity: [
                            BRICK.Radon_Concentration,
                            QUDTQK.ActivityConcentration,
                        ],
                    },
                    "Particulate_Matter_Sensor": {
                        # TODO(Brick 2.0): BRICK.hasSubstance: BRICK.Particulate_Matter,  # conflicts with current BRICK.Air
                        "tags": [TAG.Point, TAG.Sensor, TAG.Particulate, TAG.Matter],
                        BRICK.hasSubstance: BRICK.Air,
                        BRICK.hasQuantity: BRICK.Air_Quality,
                        "subclasses": {
                            "PM1_Sensor": {
                                # TODO(Brick 2.0): BRICK.hasSubstance: BRICK.PM1,  # conflicts with current BRICK.Air
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Particulate,
                                    TAG.Matter,
                                    TAG.PM1,
                                ],
                                BRICK.hasSubstance: BRICK.Air,
                                BRICK.hasQuantity: [
                                    BRICK.PM1_Concentration,
                                    QUDTQK.MassDensity,
                                ],
                                "subclasses": {
                                    "PM1_Level_Sensor": {
                                        BRICK.hasSubstance: BRICK.PM1,
                                        BRICK.hasQuantity: [
                                            BRICK.PM1_Concentration,
                                            QUDTQK.MassDensity,
                                        ],
                                        "tags": [
                                            TAG.Point,
                                            TAG.Level,
                                            TAG.Sensor,
                                            TAG.Particulate,
                                            TAG.Matter,
                                            TAG.PM1,
                                        ],
                                    }
                                },
                            },
                            "PM10_Sensor": {
                                # TODO(Brick 2.0): BRICK.hasSubstance: BRICK.PM10,  # conflicts with current BRICK.Air
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Particulate,
                                    TAG.Matter,
                                    TAG.PM10,
                                ],
                                BRICK.hasSubstance: BRICK.Air,
                                BRICK.hasQuantity: [
                                    BRICK.PM10_Concentration,
                                    QUDTQK.MassDensity,
                                ],
                                "subclasses": {
                                    "PM10_Level_Sensor": {
                                        BRICK.hasSubstance: BRICK.PM10,
                                        BRICK.hasQuantity: [
                                            BRICK.PM10_Concentration,
                                            QUDTQK.MassDensity,
                                        ],
                                        "tags": [
                                            TAG.Point,
                                            TAG.Level,
                                            TAG.Sensor,
                                            TAG.Particulate,
                                            TAG.Matter,
                                            TAG.PM10,
                                        ],
                                    }
                                },
                            },
                            "PM2.5_Sensor": {
                                # TODO(Brick 2.0): BRICK.hasSubstance: BRICK["PM2.5"],  # conflicts with current BRICK.Air
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Particulate,
                                    TAG.Matter,
                                    TAG["PM2.5"],
                                ],
                                BRICK.hasSubstance: BRICK.Air,
                                BRICK.hasQuantity: [
                                    BRICK["PM2.5_Concentration"],
                                    QUDTQK.MassDensity,
                                ],
                                "subclasses": {
                                    "PM2.5_Level_Sensor": {
                                        BRICK.hasSubstance: BRICK["PM2.5"],
                                        BRICK.hasQuantity: [
                                            BRICK["PM2.5_Concentration"],
                                            QUDTQK.MassDensity,
                                        ],
                                        "tags": [
                                            TAG.Point,
                                            TAG.Level,
                                            TAG.Sensor,
                                            TAG.Particulate,
                                            TAG.Matter,
                                            TAG["PM2.5"],
                                        ],
                                    }
                                },
                            },
                            "TVOC_Sensor": {
                                BRICK.ofConstituent: BRICK.TVOC,
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Particulate,
                                    TAG.Matter,
                                    TAG.TVOC,
                                ],
                                BRICK.hasSubstance: BRICK.Air,
                                BRICK.hasQuantity: [
                                    BRICK.TVOC_Concentration,
                                    QUDTQK.MassDensity,
                                ],
                                "subclasses": {
                                    "TVOC_Level_Sensor": {
                                        BRICK.hasSubstance: BRICK.Air,
                                        BRICK.ofConstituent: BRICK.TVOC,
                                        BRICK.hasQuantity: [
                                            BRICK.TVOC_Concentration,
                                            QUDTQK.MassDensity,
                                        ],
                                        "tags": [
                                            TAG.Point,
                                            TAG.Level,
                                            TAG.Sensor,
                                            TAG.Particulate,
                                            TAG.Matter,
                                            TAG.TVOC,
                                        ],
                                    }
                                },
                            },
                        },
                    },
                },
            },
            "Air_Grains_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Air, TAG.Grains],
                BRICK.hasSubstance: BRICK.Air,
                BRICK.hasQuantity: QUDTQK.SpecificHumidity,
                "subclasses": {
                    "Outside_Air_Grains_Sensor": {
                        "tags": [
                            TAG.Point,
                            TAG.Outside,
                            TAG.Air,
                            TAG.Grains,
                            TAG.Sensor,
                        ],
                        BRICK.hasSubstance: BRICK.Outside_Air,
                        BRICK.hasQuantity: QUDTQK.SpecificHumidity,
                    },
                    "Return_Air_Grains_Sensor": {
                        "tags": [
                            TAG.Point,
                            TAG.Return,
                            TAG.Air,
                            TAG.Grains,
                            TAG.Sensor,
                        ],
                        BRICK.hasSubstance: BRICK.Return_Air,
                        BRICK.hasQuantity: QUDTQK.SpecificHumidity,
                    },
                },
            },
            "Angle_Sensor": {
                BRICK.hasQuantity: QUDTQK.Angle,
                "subclasses": {
                    "Solar_Azimuth_Angle_Sensor": {
                        BRICK.hasPhenomenon: BRICK.Solar,
                        BRICK.hasQuantity: [QUDTQK.Angle, QUDTQK.Azimuth],
                        "tags": [
                            TAG.Point,
                            TAG.Solar,
                            TAG.Azimuth,
                            TAG.Angle,
                            TAG.Sensor,
                        ],
                    },
                    "Solar_Zenith_Angle_Sensor": {
                        # TODO(Brick 2.0): BRICK.hasQuantity: QUDTQK.Zenith,  # not defined in QUDT
                        BRICK.hasPhenomenon: BRICK.Solar,
                        "tags": [
                            TAG.Point,
                            TAG.Solar,
                            TAG.Zenith,
                            TAG.Angle,
                            TAG.Sensor,
                        ],
                        BRICK.hasQuantity: QUDTQK.ZenithAngle,
                    },
                },
                "tags": [TAG.Point, TAG.Angle, TAG.Sensor],
            },
            "Capacity_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Capacity],
                BRICK.hasQuantity: QUDTQK.DimensionlessRatio,
            },
            "Contact_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Contact],
                BRICK.hasQuantity: QUDTQK.Dimensionless,
            },
            "Conductivity_Sensor": {
                # IFC ConductanceSensor
                # TODO: pull from
                # https://technical.buildingsmart.org/standards/ifc/ifc-schema-specifications/
                "tags": [TAG.Point, TAG.Sensor, TAG.Conductivity],
                BRICK.hasQuantity: QUDTQK.ElectricConductivity,
                "subclasses": {
                    "Deionised_Water_Conductivity_Sensor": {
                        "tags": [
                            TAG.Point,
                            TAG.Sensor,
                            TAG.Conductivity,
                            TAG.Water,
                            TAG.Deionised,
                        ],
                        BRICK.hasQuantity: QUDTQK.ElectricConductivity,
                        BRICK.hasSubstance: BRICK.Deionized_Water,
                    }
                },
            },
            "Current_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Current],
                BRICK.hasQuantity: QUDTQK.ElectricCurrent,
                "subclasses": {
                    "Load_Current_Sensor": {
                        "tags": [TAG.Point, TAG.Load, TAG.Current, TAG.Sensor],
                    },
                    "Motor_Current_Sensor": {
                        BRICK.ofEquipment: BRICK.Motor,
                        "tags": [TAG.Point, TAG.Motor, TAG.Current, TAG.Sensor],
                    },
                    "Current_Output_Sensor": {
                        "tags": [TAG.Point, TAG.Current, TAG.Output, TAG.Sensor],
                        "subclasses": {
                            "Photovoltaic_Current_Output_Sensor": {
                                "aliases": [BRICK["PV_Current_Output_Sensor"]],
                                "tags": [
                                    TAG.Point,
                                    TAG.Photovoltaic,
                                    TAG.PV,
                                    TAG.Current,
                                    TAG.Output,
                                    TAG.Sensor,
                                ],
                            },
                        },
                    },
                },
            },
            "Position_Sensor": {
                BRICK.hasQuantity: [BRICK.Position, QUDTQK.OpeningRatio],
                "tags": [TAG.Point, TAG.Position, TAG.Sensor],
                "subclasses": {
                    "Sash_Position_Sensor": {
                        # TODO(Brick 2.0): BRICK.ofEquipment: BRICK.Fume_Hood_Sash,  # Fume_Hood_Sash is not defined in Brick yet
                        BRICK.hasQuantity: [BRICK.Position, QUDTQK.OpeningRatio],
                        "tags": [TAG.Point, TAG.Sash, TAG.Position, TAG.Sensor],
                    },
                    "Damper_Position_Sensor": {
                        BRICK.ofEquipment: BRICK.Damper,
                        BRICK.hasQuantity: [BRICK.Position, QUDTQK.OpeningRatio],
                        "tags": [TAG.Point, TAG.Damper, TAG.Position, TAG.Sensor],
                    },
                    "Valve_Position_Sensor": {
                        BRICK.ofEquipment: BRICK.Valve,
                        BRICK.hasQuantity: [BRICK.Position, QUDTQK.OpeningRatio],
                        "tags": [TAG.Point, TAG.Valve, TAG.Position, TAG.Sensor],
                    },
                },
            },
            "Demand_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Demand],
                BRICK.hasQuantity: QUDTQK.Power,
                "subclasses": {
                    "Peak_Demand_Sensor": {
                        "tags": [
                            TAG.Point,
                            TAG.Peak,
                            TAG.Power,
                            TAG.Demand,
                            TAG.Sensor,
                            TAG.Electric,
                        ],
                        BRICK.hasQuantity: QUDTQK.Power,
                    },
                    "Cooling_Demand_Sensor": {
                        BRICK.ofProcess: BRICK.Cooling,
                        "tags": [TAG.Point, TAG.Sensor, TAG.Demand, TAG.Cool],
                        "subclasses": {
                            "Average_Cooling_Demand_Sensor": {
                                BRICK.ofProcess: BRICK.Cooling,
                                "parents": [BRICK.Average_Demand_Sensor],
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Demand,
                                    TAG.Cool,
                                    TAG.Average,
                                ],
                            },
                        },
                    },
                    "Heating_Demand_Sensor": {
                        BRICK.ofProcess: BRICK.Heating,
                        "tags": [TAG.Point, TAG.Sensor, TAG.Demand, TAG.Heat],
                        "subclasses": {
                            "Average_Heating_Demand_Sensor": {
                                BRICK.ofProcess: BRICK.Heating,
                                "parents": [BRICK.Average_Demand_Sensor],
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Demand,
                                    TAG.Heat,
                                    TAG.Average,
                                ],
                            },
                        },
                    },
                },
            },
            "Dewpoint_Sensor": {
                BRICK.hasQuantity: QUDTQK.DewPointTemperature,
                "tags": [TAG.Point, TAG.Sensor, TAG.Dewpoint],
                "subclasses": {
                    "Outside_Air_Dewpoint_Sensor": {
                        "tags": [
                            TAG.Point,
                            TAG.Sensor,
                            TAG.Dewpoint,
                            TAG.Air,
                            TAG.Outside,
                        ],
                        BRICK.hasQuantity: QUDTQK.DewPointTemperature,
                        BRICK.hasSubstance: BRICK.Outside_Air,
                    },
                    "Return_Air_Dewpoint_Sensor": {
                        "tags": [
                            TAG.Point,
                            TAG.Sensor,
                            TAG.Dewpoint,
                            TAG.Air,
                            TAG.Return,
                        ],
                        BRICK.hasQuantity: QUDTQK.DewPointTemperature,
                        BRICK.hasSubstance: BRICK.Return_Air,
                    },
                    "Exhaust_Air_Dewpoint_Sensor": {
                        "tags": [
                            TAG.Point,
                            TAG.Sensor,
                            TAG.Dewpoint,
                            TAG.Air,
                            TAG.Exhaust,
                        ],
                        BRICK.hasQuantity: QUDTQK.DewPointTemperature,
                        BRICK.hasSubstance: BRICK.Exhaust_Air,
                    },
                    "Supply_Air_Dewpoint_Sensor": {
                        "aliases": [BRICK["Discharge_Air_Dewpoint_Sensor"]],
                        "tags": [
                            TAG.Point,
                            TAG.Sensor,
                            TAG.Dewpoint,
                            TAG.Air,
                            TAG.Supply,
                            TAG.Discharge,
                        ],
                        BRICK.hasQuantity: QUDTQK.DewPointTemperature,
                        BRICK.hasSubstance: [BRICK.Discharge_Air, BRICK.Supply_Air],
                    },
                    "Zone_Air_Dewpoint_Sensor": {
                        "tags": [
                            TAG.Point,
                            TAG.Sensor,
                            TAG.Dewpoint,
                            TAG.Air,
                            TAG.Zone,
                        ],
                        BRICK.hasQuantity: QUDTQK.DewPointTemperature,
                        BRICK.hasSubstance: BRICK.Zone_Air,
                    },
                },
            },
            "Direction_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Direction],
                BRICK.hasQuantity: BRICK.Direction,
                "subclasses": {
                    "Wind_Direction_Sensor": {
                        BRICK.hasPhenomenon: BRICK.Wind,
                        "tags": [TAG.Point, TAG.Sensor, TAG.Direction, TAG.Wind],
                        BRICK.hasQuantity: [BRICK.Wind_Direction, QUDTQK.Azimuth],
                    }
                },
            },
            "Energy_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Energy],
                BRICK.hasQuantity: QUDTQK.Energy,
                "subclasses": {
                    "Electric_Energy_Sensor": {
                        "tags": [TAG.Point, TAG.Sensor, TAG.Energy, TAG.Electric],
                        BRICK.hasQuantity: QUDTQK.ElectricEnergy,
                        "subclasses": {
                            "Apparent_Energy_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Energy,
                                    TAG.Electric,
                                    TAG.Apparent,
                                ],
                                BRICK.hasQuantity: QUDTQK.ApparentEnergy,
                            },
                            "Reactive_Energy_Sensor": {
                                BRICK.hasQuantity: QUDTQK.ReactiveEnergy,
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Energy,
                                    TAG.Electric,
                                    TAG.Reactive,
                                ],
                            },
                        },
                    }
                },
            },
            "Enthalpy_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Enthalpy],
                BRICK.hasQuantity: QUDTQK.Enthalpy,
                "subclasses": {
                    "Air_Enthalpy_Sensor": {
                        BRICK.hasQuantity: QUDTQK.Enthalpy,
                        BRICK.hasSubstance: BRICK.Air,
                        "subclasses": {
                            "Outside_Air_Enthalpy_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Outside,
                                    TAG.Air,
                                    TAG.Enthalpy,
                                    TAG.Sensor,
                                ],
                                BRICK.hasQuantity: QUDTQK.Enthalpy,
                                BRICK.hasSubstance: BRICK.Outside_Air,
                            },
                            "Return_Air_Enthalpy_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Return,
                                    TAG.Air,
                                    TAG.Enthalpy,
                                    TAG.Sensor,
                                ],
                                BRICK.hasQuantity: QUDTQK.Enthalpy,
                                BRICK.hasSubstance: BRICK.Return_Air,
                            },
                        },
                        "tags": [TAG.Point, TAG.Air, TAG.Enthalpy, TAG.Sensor],
                    }
                },
            },
            "Fire_Sensor": {
                BRICK.hasPhenomenon: BRICK.Fire,
                "tags": [TAG.Point, TAG.Sensor, TAG.Fire],
                BRICK.hasQuantity: QUDTQK.Dimensionless,
            },
            "Flow_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Flow],
                BRICK.hasQuantity: QUDTQK.VolumeFlowRate,
                "subclasses": {
                    "Natural_Gas_Flow_Sensor": {
                        BRICK.hasSubstance: BRICK.Natural_Gas,
                        BRICK.hasQuantity: QUDTQK.VolumeFlowRate,
                        "tags": [TAG.Point, TAG.Sensor, TAG.Natural, TAG.Gas, TAG.Flow],
                    },
                    "Air_Flow_Sensor": {
                        "tags": [TAG.Point, TAG.Sensor, TAG.Flow, TAG.Air],
                        BRICK.hasQuantity: QUDTQK.VolumeFlowRate,
                        BRICK.hasSubstance: BRICK.Air,
                        "subclasses": {
                            "Bypass_Air_Flow_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Flow,
                                    TAG.Air,
                                    TAG.Bypass,
                                ],
                                BRICK.hasQuantity: QUDTQK.VolumeFlowRate,
                                BRICK.hasSubstance: BRICK.Bypass_Air,
                            },
                            "Exhaust_Air_Flow_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Flow,
                                    TAG.Air,
                                    TAG.Exhaust,
                                ],
                                BRICK.hasQuantity: QUDTQK.VolumeFlowRate,
                                BRICK.hasSubstance: BRICK.Exhaust_Air,
                                "subclasses": {
                                    "Exhaust_Air_Stack_Flow_Sensor": {
                                        # TODO(Brick 2.0): BRICK.ofEquipment: BRICK.Exhaust_Air_Stack,  # Exhaust_Air_Stack is not defined in Brick yet
                                        BRICK.hasSubstance: BRICK.Air,
                                        "tags": [
                                            TAG.Point,
                                            TAG.Exhaust,
                                            TAG.Air,
                                            TAG.Stack,
                                            TAG.Flow,
                                            TAG.Sensor,
                                        ],
                                    }
                                },
                            },
                            "Fume_Hood_Air_Flow_Sensor": {
                                BRICK.ofEquipment: BRICK.Fume_Hood,
                                BRICK.hasSubstance: BRICK.Air,
                                "tags": [
                                    TAG.Point,
                                    TAG.Fume,
                                    TAG.Hood,
                                    TAG.Air,
                                    TAG.Flow,
                                    TAG.Sensor,
                                ],
                            },
                            "Mixed_Air_Flow_Sensor": {
                                BRICK.hasQuantity: QUDTQK.VolumeFlowRate,
                                BRICK.hasSubstance: BRICK.Mixed_Air,
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Flow,
                                    TAG.Air,
                                    TAG.Mixed,
                                ],
                            },
                            "Outside_Air_Flow_Sensor": {
                                BRICK.hasQuantity: QUDTQK.VolumeFlowRate,
                                BRICK.hasSubstance: BRICK.Outside_Air,
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Flow,
                                    TAG.Air,
                                    TAG.Outside,
                                ],
                            },
                            "Return_Air_Flow_Sensor": {
                                BRICK.hasQuantity: QUDTQK.VolumeFlowRate,
                                BRICK.hasSubstance: BRICK.Return_Air,
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Flow,
                                    TAG.Air,
                                    TAG.Return,
                                ],
                            },
                            "Supply_Air_Flow_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Flow,
                                    TAG.Air,
                                    TAG.Supply,
                                    TAG.Discharge,
                                ],
                                BRICK.hasQuantity: QUDTQK.VolumeFlowRate,
                                BRICK.hasSubstance: [
                                    BRICK.Supply_Air,
                                    BRICK.Discharge_Air,
                                ],
                                "aliases": [BRICK["Discharge_Air_Flow_Sensor"]],
                                "subclasses": {
                                    "Average_Supply_Air_Flow_Sensor": {
                                        BRICK.hasSubstance: BRICK.Supply_Air,
                                        "parents": [BRICK.Average_Sensor],
                                        "aliases": [
                                            BRICK["Average_Discharge_Air_Flow_Sensor"]
                                        ],
                                        "tags": [
                                            TAG.Point,
                                            TAG.Average,
                                            TAG.Supply,
                                            TAG.Discharge,
                                            TAG.Air,
                                            TAG.Flow,
                                            TAG.Sensor,
                                        ],
                                    }
                                },
                            },
                        },
                    },
                    "Water_Flow_Sensor": {
                        "tags": [TAG.Point, TAG.Sensor, TAG.Flow, TAG.Water],
                        BRICK.hasQuantity: QUDTQK.VolumeFlowRate,
                        BRICK.hasSubstance: BRICK.Water,
                        "subclasses": {
                            "Condenser_Water_Flow_Sensor": {
                                BRICK.hasQuantity: QUDTQK.VolumeFlowRate,
                                BRICK.hasSubstance: BRICK.Condenser_Water,
                                "tags": [
                                    TAG.Condenser,
                                    TAG.Water,
                                    TAG.Flow,
                                    TAG.Sensor,
                                    TAG.Point,
                                ],
                            },
                            "Entering_Water_Flow_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Entering,
                                    TAG.Water,
                                    TAG.Flow,
                                    TAG.Sensor,
                                ],
                                BRICK.hasQuantity: QUDTQK.VolumeFlowRate,
                                BRICK.hasSubstance: BRICK.Entering_Water,
                                "subclasses": {
                                    "Entering_Chilled_Water_Flow_Sensor": {
                                        "tags": [
                                            TAG.Point,
                                            TAG.Sensor,
                                            TAG.Flow,
                                            TAG.Water,
                                            TAG.Entering,
                                            TAG.Chilled,
                                        ],
                                        BRICK.hasQuantity: QUDTQK.VolumeFlowRate,
                                        BRICK.hasSubstance: BRICK.Entering_Chilled_Water,
                                        "parents": [BRICK.Chilled_Water_Flow_Sensor],
                                    },
                                    "Entering_Hot_Water_Flow_Sensor": {
                                        "tags": [
                                            TAG.Point,
                                            TAG.Hot,
                                            TAG.Water,
                                            TAG.Entering,
                                            TAG.Flow,
                                            TAG.Sensor,
                                        ],
                                        BRICK.hasQuantity: QUDTQK.VolumeFlowRate,
                                        BRICK.hasSubstance: BRICK.Entering_Hot_Water,
                                        "parents": [BRICK.Hot_Water_Flow_Sensor],
                                    },
                                    "Entering_Condenser_Water_Flow_Sensor": {
                                        BRICK.hasQuantity: QUDTQK.VolumeFlowRate,
                                        BRICK.hasSubstance: BRICK.Entering_Condenser_Water,
                                        "tags": [
                                            TAG.Point,
                                            TAG.Sensor,
                                            TAG.Flow,
                                            TAG.Water,
                                            TAG.Entering,
                                            TAG.Condenser,
                                        ],
                                    },
                                },
                            },
                            "Bypass_Water_Flow_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Bypass,
                                    TAG.Water,
                                    TAG.Flow,
                                    TAG.Sensor,
                                ],
                                BRICK.hasQuantity: QUDTQK.VolumeFlowRate,
                                BRICK.hasSubstance: BRICK.Bypass_Water,
                            },
                            "Hot_Water_Flow_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Flow,
                                    TAG.Water,
                                    TAG.Hot,
                                ],
                                BRICK.hasQuantity: QUDTQK.VolumeFlowRate,
                                BRICK.hasSubstance: BRICK.Hot_Water,
                            },
                            "Chilled_Water_Flow_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Chilled,
                                    TAG.Water,
                                    TAG.Flow,
                                    TAG.Sensor,
                                ],
                                BRICK.hasQuantity: QUDTQK.VolumeFlowRate,
                                BRICK.hasSubstance: BRICK.Chilled_Water,
                            },
                            "Leaving_Water_Flow_Sensor": {
                                BRICK.hasQuantity: QUDTQK.VolumeFlowRate,
                                BRICK.hasSubstance: BRICK.Leaving_Water,
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Flow,
                                    TAG.Water,
                                    TAG.Leaving,
                                ],
                                "subclasses": {
                                    "Leaving_Chilled_Water_Flow_Sensor": {
                                        "tags": [
                                            TAG.Point,
                                            TAG.Sensor,
                                            TAG.Flow,
                                            TAG.Water,
                                            TAG.Leaving,
                                            TAG.Chilled,
                                        ],
                                        BRICK.hasQuantity: QUDTQK.VolumeFlowRate,
                                        BRICK.hasSubstance: BRICK.Leaving_Chilled_Water,
                                        "parents": [BRICK.Chilled_Water_Flow_Sensor],
                                    },
                                    "Leaving_Hot_Water_Flow_Sensor": {
                                        "tags": [
                                            TAG.Point,
                                            TAG.Sensor,
                                            TAG.Flow,
                                            TAG.Water,
                                            TAG.Leaving,
                                            TAG.Hot,
                                        ],
                                        BRICK.hasQuantity: QUDTQK.VolumeFlowRate,
                                        BRICK.hasSubstance: BRICK.Leaving_Hot_Water,
                                        "parents": [BRICK.Hot_Water_Flow_Sensor],
                                    },
                                    "Leaving_Condenser_Water_Flow_Sensor": {
                                        BRICK.hasQuantity: QUDTQK.VolumeFlowRate,
                                        BRICK.hasSubstance: BRICK.Leaving_Condenser_Water,
                                        "parents": [BRICK.Condenser_Water_Flow_Sensor],
                                        "tags": [
                                            TAG.Point,
                                            TAG.Sensor,
                                            TAG.Flow,
                                            TAG.Water,
                                            TAG.Leaving,
                                            TAG.Condenser,
                                        ],
                                    },
                                },
                            },
                        },
                    },
                },
            },
            "Waste_Amount_Sensor": {
                "tags": [TAG.Waste, TAG.Amount, TAG.Sensor],
                BRICK.hasQuantity: QUDTQK.Mass,
            },
            "Frequency_Sensor": {
                BRICK.hasQuantity: QUDTQK.Frequency,
                "tags": [TAG.Point, TAG.Sensor, TAG.Frequency],
                "subclasses": {
                    "Output_Frequency_Sensor": {
                        "tags": [TAG.Point, TAG.Output, TAG.Frequency, TAG.Sensor],
                    }
                },
            },
            "Rate_Of_Change_Of_Frequency_Sensor": {
                BRICK.hasQuantity: QUDTQK.RateOfChangeOfFrequency,
                "tags": [TAG.Point, TAG.Sensor, TAG.Rate, TAG.Change, TAG.Frequency],
            },
            "Frost_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Frost],
                "parents": [BRICK.Temperature_Sensor],
                BRICK.hasQuantity: QUDTQK.Temperature,
                BRICK.hasSubstance: BRICK.Frost,
            },
            "Gas_Sensor": {
                BRICK.hasSubstance: BRICK.Gas,
                "tags": [TAG.Point, TAG.Sensor, TAG.Gas],
                BRICK.hasQuantity: QUDTQK.Dimensionless,
            },
            "Hail_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Hail],
                BRICK.hasSubstance: BRICK.Hail,
                BRICK.hasQuantity: QUDTQK.Dimensionless,
            },
            "Humidity_Sensor": {
                # TODO(Brick 2.0): BRICK.hasQuantity: QUDTQK.RelativeHumidity,  # would also apply to subclass Absolute_Humidity_Sensor
                BRICK.hasSubstance: BRICK.Air,
                BRICK.hasQuantity: QUDTQK.PressureRatio,
                "tags": [TAG.Point, TAG.Sensor, TAG.Humidity],
                "subclasses": {
                    "Absolute_Humidity_Sensor": {
                        "tags": [
                            TAG.Point,
                            TAG.Sensor,
                            TAG.Humidity,
                            TAG.Air,
                            TAG.Absolute,
                        ],
                        BRICK.hasQuantity: QUDTQK.AbsoluteHumidity,
                        BRICK.hasSubstance: BRICK.Air,
                    },
                    "Relative_Humidity_Sensor": {
                        "tags": [
                            TAG.Point,
                            TAG.Sensor,
                            TAG.Humidity,
                            TAG.Air,
                            TAG.Relative,
                        ],
                        BRICK.hasQuantity: QUDTQK.RelativeHumidity,
                        BRICK.hasSubstance: BRICK.Air,
                        "subclasses": {
                            "Exhaust_Air_Humidity_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Humidity,
                                    TAG.Relative,
                                    TAG.Air,
                                    TAG.Exhaust,
                                ],
                                BRICK.hasQuantity: QUDTQK.RelativeHumidity,
                                BRICK.hasSubstance: BRICK.Exhaust_Air,
                            },
                            "Outside_Air_Humidity_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Humidity,
                                    TAG.Relative,
                                    TAG.Air,
                                    TAG.Outside,
                                ],
                                BRICK.hasQuantity: QUDTQK.RelativeHumidity,
                                BRICK.hasSubstance: BRICK.Outside_Air,
                            },
                            "Return_Air_Humidity_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Humidity,
                                    TAG.Relative,
                                    TAG.Air,
                                    TAG.Return,
                                ],
                                BRICK.hasQuantity: QUDTQK.RelativeHumidity,
                                BRICK.hasSubstance: BRICK.Return_Air,
                            },
                            "Supply_Air_Humidity_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Humidity,
                                    TAG.Relative,
                                    TAG.Air,
                                    TAG.Supply,
                                    TAG.Discharge,
                                ],
                                "aliases": [BRICK["Discharge_Air_Humidity_Sensor"]],
                                BRICK.hasQuantity: QUDTQK.RelativeHumidity,
                                BRICK.hasSubstance: [
                                    BRICK.Supply_Air,
                                    BRICK.Discharge_Air,
                                ],
                            },
                            "Zone_Air_Humidity_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Humidity,
                                    TAG.Relative,
                                    TAG.Air,
                                    TAG.Zone,
                                ],
                                BRICK.hasQuantity: QUDTQK.RelativeHumidity,
                                BRICK.hasSubstance: BRICK.Zone_Air,
                            },
                            "Mixed_Air_Humidity_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Humidity,
                                    TAG.Relative,
                                    TAG.Air,
                                    TAG.Mixed,
                                ],
                                BRICK.hasQuantity: QUDTQK.RelativeHumidity,
                                BRICK.hasSubstance: BRICK.Mixed_Air,
                            },
                        },
                    },
                },
            },
            "Illuminance_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Illuminance],
                BRICK.hasQuantity: QUDTQK.Illuminance,
                "subclasses": {
                    "Outside_Illuminance_Sensor": {
                        "tags": [TAG.Point, TAG.Sensor, TAG.Illuminance, TAG.Outside],
                    }
                },
            },
            "Imbalance_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Imbalance],
                BRICK.hasQuantity: QUDTQK.Dimensionless,
                "subclasses": {
                    "Current_Imbalance_Sensor": {
                        "tags": [TAG.Point, TAG.Sensor, TAG.Imbalance, TAG.Current],
                        BRICK.hasQuantity: QUDTQK.ElectricCurrentImbalance,
                    },
                    "Voltage_Imbalance_Sensor": {
                        "tags": [TAG.Point, TAG.Sensor, TAG.Imbalance, TAG.Voltage],
                        BRICK.hasQuantity: QUDTQK.VoltageImbalance,
                    },
                },
            },
            "Luminance_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Luminance],
                BRICK.hasQuantity: QUDTQK.Luminance,
            },
            "Motion_Sensor": {
                # TODO(Brick 2.0): BRICK.hasEnumeration: BRICK["EnumerationKind-Motion"],  # a point has a quantity or an enumeration, not both; 1.x has hasQuantity QUDTQK.Dimensionless
                "tags": [TAG.Point, TAG.Sensor, TAG.Motion],
                BRICK.hasQuantity: QUDTQK.Dimensionless,
                "subclasses": {
                    "PIR_Sensor": {"tags": [TAG.Point, TAG.Sensor, TAG.PIR]}
                },
            },
            "Occupancy_Sensor": {
                # TODO(Brick 2.0): BRICK.hasEnumeration: BRICK["EnumerationKind-Occupancy"],  # a point has a quantity or an enumeration, not both; 1.x has hasQuantity BRICK.Occupancy
                "tags": [TAG.Point, TAG.Sensor, TAG.Occupancy],
                BRICK.hasQuantity: BRICK.Occupancy,
            },
            "Occupancy_Count_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Occupancy, TAG.Count],
                BRICK.hasQuantity: QUDTQK.Population,
            },
            "Piezoelectric_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Piezoelectric],
                BRICK.hasQuantity: QUDTQK.Dimensionless,
            },
            "Pressure_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Pressure],
                BRICK.hasQuantity: QUDTQK.Pressure,
                "subclasses": {
                    "Gauge_Pressure_Sensor": {
                        "tags": [TAG.Point, TAG.Sensor, TAG.Pressure, TAG.Gauge],
                        BRICK.hasQuantity: QUDTQK.GaugePressure,
                        "subclasses": {
                            "Chilled_Water_Gauge_Pressure_Sensor": {
                                BRICK.hasSubstance: BRICK.Chilled_Water,
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Chilled,
                                    TAG.Water,
                                    TAG.Gauge,
                                    TAG.Pressure,
                                ],
                            },
                            "Hot_Water_Gauge_Pressure_Sensor": {
                                BRICK.hasSubstance: BRICK.Hot_Water,
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Hot,
                                    TAG.Water,
                                    TAG.Gauge,
                                    TAG.Pressure,
                                ],
                            },
                        },
                    },
                    "Air_Pressure_Sensor": {
                        "tags": [TAG.Point, TAG.Sensor, TAG.Pressure, TAG.Air],
                        BRICK.hasSubstance: BRICK.Air,
                        BRICK.hasQuantity: QUDTQK.Pressure,
                    },
                    "Differential_Pressure_Sensor": {
                        BRICK.isDifferential: Literal(True),
                        "tags": [TAG.Point, TAG.Sensor, TAG.Pressure, TAG.Differential],
                        BRICK.hasQuantity: BRICK.Differential_Pressure,
                        "subclasses": {
                            "Air_Differential_Pressure_Sensor": {
                                BRICK.isDifferential: Literal(True),
                                BRICK.hasQuantity: BRICK.Differential_Pressure,
                                BRICK.hasSubstance: BRICK.Air,
                                "tags": [
                                    TAG.Point,
                                    TAG.Air,
                                    TAG.Sensor,
                                    TAG.Pressure,
                                    TAG.Differential,
                                ],
                                "parents": [BRICK["Air_Pressure_Sensor"]],
                                "subclasses": {
                                    "Exhaust_Air_Differential_Pressure_Sensor": {
                                        BRICK.isDifferential: Literal(True),
                                        BRICK.hasQuantity: BRICK.Differential_Pressure,
                                        BRICK.hasSubstance: BRICK.Exhaust_Air,
                                        "tags": [
                                            TAG.Point,
                                            TAG.Exhaust,
                                            TAG.Air,
                                            TAG.Sensor,
                                            TAG.Pressure,
                                            TAG.Differential,
                                        ],
                                    },
                                    "Return_Air_Differential_Pressure_Sensor": {
                                        BRICK.isDifferential: Literal(True),
                                        BRICK.hasQuantity: BRICK.Differential_Pressure,
                                        BRICK.hasSubstance: BRICK.Return_Air,
                                        "tags": [
                                            TAG.Point,
                                            TAG.Return,
                                            TAG.Air,
                                            TAG.Sensor,
                                            TAG.Pressure,
                                            TAG.Differential,
                                        ],
                                    },
                                    "Supply_Air_Differential_Pressure_Sensor": {
                                        BRICK.isDifferential: Literal(True),
                                        BRICK.hasQuantity: BRICK.Differential_Pressure,
                                        BRICK.hasSubstance: BRICK.Supply_Air,
                                        "aliases": [
                                            BRICK[
                                                "Discharge_Air_Differential_Pressure_Sensor"
                                            ]
                                        ],
                                        "tags": [
                                            TAG.Point,
                                            TAG.Supply,
                                            TAG.Discharge,
                                            TAG.Air,
                                            TAG.Sensor,
                                            TAG.Pressure,
                                            TAG.Differential,
                                        ],
                                    },
                                },
                            },
                            "Water_Differential_Pressure_Sensor": {
                                BRICK.hasSubstance: BRICK.Water,
                                BRICK.isDifferential: Literal(True),
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Pressure,
                                    TAG.Water,
                                    TAG.Differential,
                                ],
                                "subclasses": {
                                    "Chilled_Water_Differential_Pressure_Sensor": {
                                        BRICK.isDifferential: Literal(True),
                                        "tags": [
                                            TAG.Point,
                                            TAG.Sensor,
                                            TAG.Pressure,
                                            TAG.Differential,
                                            TAG.Water,
                                            TAG.Chilled,
                                        ],
                                        BRICK.hasQuantity: BRICK.Differential_Pressure,
                                        BRICK.hasSubstance: BRICK.Chilled_Water,
                                    },
                                    "Hot_Water_Differential_Pressure_Sensor": {
                                        BRICK.isDifferential: Literal(True),
                                        "tags": [
                                            TAG.Point,
                                            TAG.Sensor,
                                            TAG.Pressure,
                                            TAG.Differential,
                                            TAG.Water,
                                            TAG.Hot,
                                        ],
                                        BRICK.hasQuantity: BRICK.Differential_Pressure,
                                        BRICK.hasSubstance: BRICK.Hot_Water,
                                        "subclasses": {
                                            "Medium_Temperature_Hot_Water_Differential_Pressure_Sensor": {
                                                BRICK.hasSubstance: BRICK.Medium_Temperature_Hot_Water,
                                                BRICK.isDifferential: Literal(True),
                                                BRICK.hasQuantity: BRICK.Differential_Pressure,
                                                "tags": [
                                                    TAG.Point,
                                                    TAG.Medium,
                                                    TAG.Temperature,
                                                    TAG.Sensor,
                                                    TAG.Pressure,
                                                    TAG.Differential,
                                                    TAG.Water,
                                                    TAG.Hot,
                                                ],
                                            },
                                            "Domestic_Hot_Water_Differential_Pressure_Sensor": {
                                                BRICK.hasSubstance: BRICK.Domestic_Hot_Water,
                                                BRICK.isDifferential: Literal(True),
                                                BRICK.hasQuantity: BRICK.Differential_Pressure,
                                                "tags": [
                                                    TAG.Point,
                                                    TAG.Sensor,
                                                    TAG.Pressure,
                                                    TAG.Water,
                                                    TAG.Differential,
                                                    TAG.Hot,
                                                    TAG.Domestic,
                                                ],
                                            },
                                        },
                                    },
                                },
                            },
                            "Filter_Differential_Pressure_Sensor": {
                                BRICK.ofEquipment: BRICK.Filter,
                                BRICK.isDifferential: Literal(True),
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Pressure,
                                    TAG.Differential,
                                    TAG.Filter,
                                ],
                                "subclasses": {
                                    "Filter_Water_Differential_Pressure_Sensor": {
                                        BRICK.ofEquipment: BRICK.Filter,
                                        BRICK.hasSubstance: BRICK.Water,
                                        BRICK.isDifferential: Literal(True),
                                        "parents": [
                                            BRICK["Water_Differential_Pressure_Sensor"]
                                        ],
                                        "tags": [
                                            TAG.Point,
                                            TAG.Sensor,
                                            TAG.Pressure,
                                            TAG.Differential,
                                            TAG.Filter,
                                            TAG.Water,
                                        ],
                                    },
                                    "Filter_Air_Differential_Pressure_Sensor": {
                                        BRICK.ofEquipment: BRICK.Filter,
                                        BRICK.hasSubstance: BRICK.Air,
                                        BRICK.isDifferential: Literal(True),
                                        "parents": [
                                            BRICK["Air_Differential_Pressure_Sensor"]
                                        ],
                                        "tags": [
                                            TAG.Point,
                                            TAG.Sensor,
                                            TAG.Pressure,
                                            TAG.Differential,
                                            TAG.Filter,
                                            TAG.Air,
                                        ],
                                    },
                                },
                            },
                        },
                    },
                    "Static_Pressure_Sensor": {
                        BRICK.hasQuantity: [QUDTQK.Pressure, QUDTQK.StaticPressure],
                        "tags": [
                            TAG.Point,
                            TAG.Sensor,
                            TAG.Pressure,
                            TAG.Static,
                        ],
                        "subclasses": {
                            "Air_Static_Pressure_Sensor": {
                                BRICK.hasSubstance: BRICK.Air,
                                BRICK.hasQuantity: [
                                    QUDTQK.Pressure,
                                    QUDTQK.StaticPressure,
                                ],
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Pressure,
                                    TAG.Static,
                                    TAG.Air,
                                ],
                                "subclasses": {
                                    "Building_Air_Static_Pressure_Sensor": {
                                        BRICK.hasQuantity: QUDTQK.StaticPressure,
                                        BRICK.hasSubstance: BRICK.Building_Air,
                                        "tags": [
                                            TAG.Point,
                                            TAG.Building,
                                            TAG.Air,
                                            TAG.Static,
                                            TAG.Pressure,
                                            TAG.Sensor,
                                        ],
                                    },
                                    "Supply_Air_Static_Pressure_Sensor": {
                                        "tags": [
                                            TAG.Point,
                                            TAG.Sensor,
                                            TAG.Pressure,
                                            TAG.Static,
                                            TAG.Air,
                                            TAG.Supply,
                                            TAG.Discharge,
                                        ],
                                        "aliases": [
                                            BRICK[
                                                "Discharge_Air_Static_Pressure_Sensor"
                                            ]
                                        ],
                                        BRICK.hasQuantity: QUDTQK.StaticPressure,
                                        BRICK.hasSubstance: [
                                            BRICK.Supply_Air,
                                            BRICK.Discharge_Air,
                                        ],
                                    },
                                    "Exhaust_Air_Static_Pressure_Sensor": {
                                        "tags": [
                                            TAG.Point,
                                            TAG.Sensor,
                                            TAG.Pressure,
                                            TAG.Static,
                                            TAG.Air,
                                            TAG.Exhaust,
                                        ],
                                        BRICK.hasQuantity: QUDTQK.StaticPressure,
                                        BRICK.hasSubstance: BRICK.Exhaust_Air,
                                        "subclasses": {
                                            "Average_Exhaust_Air_Static_Pressure_Sensor": {
                                                BRICK.hasSubstance: BRICK.Exhaust_Air,
                                                "parents": [BRICK.Average_Sensor],
                                                "tags": [
                                                    TAG.Point,
                                                    TAG.Average,
                                                    TAG.Exhaust,
                                                    TAG.Air,
                                                    TAG.Static,
                                                    TAG.Pressure,
                                                    TAG.Sensor,
                                                ],
                                            },
                                            "Lowest_Exhaust_Air_Static_Pressure_Sensor": {
                                                "tags": [
                                                    TAG.Point,
                                                    TAG.Lowest,
                                                    TAG.Exhaust,
                                                    TAG.Air,
                                                    TAG.Static,
                                                    TAG.Pressure,
                                                    TAG.Sensor,
                                                ],
                                            },
                                        },
                                    },
                                    "Underfloor_Air_Plenum_Static_Pressure_Sensor": {
                                        BRICK.ofEquipment: BRICK.Underfloor_Air_Plenum,
                                        BRICK.hasQuantity: [
                                            QUDTQK.Pressure,
                                            QUDTQK.StaticPressure,
                                        ],
                                        "tags": [
                                            TAG.Point,
                                            TAG.Underfloor,
                                            TAG.Air,
                                            TAG.Plenum,
                                            TAG.Static,
                                            TAG.Pressure,
                                            TAG.Sensor,
                                        ],
                                    },
                                },
                            }
                        },
                    },
                    "Velocity_Pressure_Sensor": {
                        BRICK.hasQuantity: QUDTQK.DynamicPressure,
                        "subclasses": {
                            "Air_Velocity_Pressure_Sensor": {
                                BRICK.hasSubstance: BRICK.Air,
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Pressure,
                                    TAG.Velocity,
                                ],
                                BRICK.hasQuantity: QUDTQK.DynamicPressure,
                                "subclasses": {
                                    "Exhaust_Air_Velocity_Pressure_Sensor": {
                                        "tags": [
                                            TAG.Point,
                                            TAG.Sensor,
                                            TAG.Pressure,
                                            TAG.Velocity,
                                            TAG.Exhaust,
                                            TAG.Air,
                                        ],
                                        BRICK.hasQuantity: QUDTQK.DynamicPressure,
                                        BRICK.hasSubstance: BRICK.Exhaust_Air,
                                    },
                                    "Supply_Air_Velocity_Pressure_Sensor": {
                                        "tags": [
                                            TAG.Point,
                                            TAG.Sensor,
                                            TAG.Pressure,
                                            TAG.Velocity,
                                            TAG.Supply,
                                            TAG.Discharge,
                                            TAG.Air,
                                        ],
                                        "aliases": [
                                            BRICK[
                                                "Discharge_Air_Velocity_Pressure_Sensor"
                                            ]
                                        ],
                                        BRICK.hasQuantity: QUDTQK.DynamicPressure,
                                        BRICK.hasSubstance: [
                                            BRICK.Supply_Air,
                                            BRICK.Discharge_Air,
                                        ],
                                    },
                                },
                            },
                        },
                    },
                    "Water_Pressure_Sensor": {
                        BRICK.hasSubstance: BRICK.Water,
                        "tags": [TAG.Point, TAG.Sensor, TAG.Pressure, TAG.Water],
                        "subclasses": {
                            "Entering_Water_Pressure_Sensor": {
                                BRICK.hasSubstance: BRICK.Entering_Water,
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Pressure,
                                    TAG.Water,
                                    TAG.Entering,
                                ],
                            },
                            "Leaving_Water_Pressure_Sensor": {
                                BRICK.hasSubstance: BRICK.Leaving_Water,
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Pressure,
                                    TAG.Water,
                                    TAG.Leaving,
                                ],
                            },
                        },
                    },
                },
            },
            "On_Off_Cycle_Count_Sensor": {
                "tags": [
                    TAG.Point,
                    TAG.Sensor,
                    TAG.On,
                    TAG.Off,
                    TAG.Cycle,
                    TAG.Count,
                ],
                BRICK.hasQuantity: QUDTQK.Count,
                "subclasses": {
                    "Power_Cycle_Count_Sensor": {
                        BRICK.ofProcess: BRICK.Power_Cycle,
                        "tags": [
                            TAG.Point,
                            TAG.Sensor,
                            TAG.Power,
                            TAG.Cycle,
                            TAG.Count,
                        ],
                        BRICK.hasQuantity: QUDTQK.Count,
                        "aliases": [BRICK.Start_Stop_Counter],
                    },
                },
            },
            "Power_Factor_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Power, TAG.Factor],
                BRICK.hasQuantity: QUDTQK.PowerFactor,
            },
            "Power_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Power],
                BRICK.hasQuantity: QUDTQK.Power,
                "subclasses": {
                    "Thermal_Power_Sensor": {
                        "tags": [TAG.Point, TAG.Sensor, TAG.Power, TAG.Thermal],
                        BRICK.hasQuantity: QUDTQK.ThermalPower,
                        "subclasses": {
                            "Heating_Thermal_Power_Sensor": {
                                BRICK.ofProcess: BRICK.Heating,
                                "tags": [
                                    TAG.Point,
                                    TAG.Heat,
                                    TAG.Sensor,
                                    TAG.Power,
                                    TAG.Thermal,
                                ],
                            }
                        },
                    },
                    "Electric_Power_Sensor": {
                        "tags": [TAG.Point, TAG.Sensor, TAG.Power, TAG.Electric],
                        BRICK.hasQuantity: QUDTQK.ElectricPower,
                        "subclasses": {
                            "Active_Power_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Power,
                                    TAG.Real,
                                    TAG.Electric,
                                ],
                                BRICK.hasQuantity: QUDTQK.ActivePower,
                            },
                            "Apparent_Power_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Power,
                                    TAG.Apparent,
                                    TAG.Electric,
                                ],
                                BRICK.hasQuantity: QUDTQK.ApparentPower,
                            },
                            "Reactive_Power_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Power,
                                    TAG.Reactive,
                                    TAG.Electric,
                                ],
                                BRICK.hasQuantity: QUDTQK.ReactivePower,
                            },
                        },
                    },
                },
            },
            "Rain_Level_Sensor": {
                BRICK.hasSubstance: BRICK.Rain,
                "tags": [TAG.Point, TAG.Sensor, TAG.Rain],
                # TODO: substances
                BRICK.hasQuantity: [BRICK.Precipitation, QUDTQK.Depth],
            },
            "Duration_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Duration],
                # TODO: substances
                BRICK.hasQuantity: QUDTQK.Time,
                "subclasses": {
                    "Rain_Duration_Sensor": {
                        BRICK.hasSubstance: BRICK.Rain,
                        "tags": [TAG.Point, TAG.Rain, TAG.Duration, TAG.Sensor],
                    },
                    "On_Timer_Sensor": {
                        "tags": [
                            TAG.Point,
                            TAG.On,
                            TAG.Timer,
                            TAG.Run,
                            TAG.Time,
                            TAG.Sensor,
                        ],
                        "aliases": [BRICK.Run_Time_Sensor],
                    },
                },
            },
            "Refrigerant_Level_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Refrigerant, TAG.Level],
                BRICK.hasQuantity: QUDTQK.LiquidLevel,
                BRICK.hasSubstance: BRICK.Refrigerant,
            },
            "Solar_Irradiance_Sensor": {
                BRICK.hasPhenomenon: BRICK.Solar,
                "tags": [TAG.Point, TAG.Sensor, TAG.Irradiance, TAG.Solar],
                BRICK.hasQuantity: [BRICK.Solar_Irradiance, QUDTQK.Irradiance],
            },
            "Speed_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Speed],
                BRICK.hasQuantity: SPEED_QUANTITY_KINDS,
                "subclasses": {
                    "Differential_Speed_Sensor": {
                        BRICK.isDifferential: Literal(True),
                        "tags": [TAG.Point, TAG.Sensor, TAG.Speed, TAG.Differential],
                    },
                    "Motor_Speed_Sensor": {
                        BRICK.ofEquipment: BRICK.Motor,
                        "tags": [TAG.Point, TAG.Motor, TAG.Speed, TAG.Sensor],
                        BRICK.hasQuantity: ROTATIONAL_SPEED_QUANTITY_KINDS,
                    },
                    "Wind_Speed_Sensor": {
                        BRICK.hasPhenomenon: BRICK.Wind,
                        "tags": [TAG.Point, TAG.Sensor, TAG.Speed, TAG.Wind],
                        BRICK.hasQuantity: LINEAR_SPEED_QUANTITY_KINDS,
                    },
                },
            },
            "Torque_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Torque],
                BRICK.hasQuantity: QUDTQK.Torque,
                "subclasses": {
                    "Motor_Torque_Sensor": {
                        BRICK.ofEquipment: BRICK.Motor,
                        "tags": [TAG.Point, TAG.Motor, TAG.Torque, TAG.Sensor],
                    }
                },
            },
            "Voltage_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Voltage],
                BRICK.hasQuantity: QUDTQK.Voltage,
                "subclasses": {
                    "Battery_Voltage_Sensor": {
                        BRICK.ofEquipment: BRICK.Battery,
                        "tags": [TAG.Point, TAG.Sensor, TAG.Voltage, TAG.Battery],
                    },
                    "DC_Bus_Voltage_Sensor": {
                        "tags": [TAG.Point, TAG.Dc, TAG.Bus, TAG.Voltage, TAG.Sensor],
                    },
                    "Output_Voltage_Sensor": {
                        "tags": [TAG.Point, TAG.Output, TAG.Voltage, TAG.Sensor],
                    },
                },
            },
            "Water_Level_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Water, TAG.Level],
                BRICK.hasQuantity: QUDTQK.LiquidLevel,
                BRICK.hasSubstance: BRICK.Water,
                "subclasses": {
                    "Deionised_Water_Level_Sensor": {
                        "tags": [
                            TAG.Point,
                            TAG.Sensor,
                            TAG.Water,
                            TAG.Level,
                            TAG.Deionised,
                        ],
                        BRICK.hasQuantity: QUDTQK.LiquidLevel,
                        BRICK.hasSubstance: BRICK.Deionized_Water,
                    },
                    "Collection_Basin_Water_Level_Sensor": {
                        "tags": [
                            TAG.Collection,
                            TAG.Basin,
                            TAG.Water,
                            TAG.Level,
                            TAG.Sensor,
                            TAG.Point,
                        ],
                        BRICK.hasQuantity: QUDTQK.LiquidLevel,
                        BRICK.hasSubstance: BRICK.Collection_Basin_Water,
                    },
                },
            },
            "Water_Leak_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Water, TAG.Leak],
                BRICK.hasQuantity: QUDTQK.Dimensionless,
                BRICK.hasSubstance: BRICK.Water,
            },
            "Generation_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Generation],
                BRICK.hasQuantity: QUDTQK.Dimensionless,
                "subclasses": {
                    "Energy_Generation_Sensor": {
                        "tags": [TAG.Point, TAG.Sensor, TAG.Generation, TAG.Energy],
                        BRICK.hasQuantity: QUDTQK.Energy,
                    }
                },
            },
            "Usage_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Usage],
                BRICK.hasQuantity: QUDTQK.Dimensionless,
                "subclasses": {
                    "Natural_Gas_Usage_Sensor": {
                        BRICK.hasSubstance: BRICK.Natural_Gas,
                        BRICK.hasQuantity: QUDTQK.Volume,
                        "tags": [
                            TAG.Point,
                            TAG.Sensor,
                            TAG.Usage,
                            TAG.Natural,
                            TAG.Gas,
                        ],
                    },
                    "Steam_Usage_Sensor": {
                        BRICK.hasSubstance: BRICK.Steam,
                        BRICK.hasQuantity: QUDTQK.Volume,
                        "tags": [TAG.Point, TAG.Sensor, TAG.Usage, TAG.Steam],
                    },
                    "Energy_Usage_Sensor": {
                        "parents": [BRICK.Energy_Sensor],
                        BRICK.hasQuantity: QUDTQK.Energy,
                        "tags": [TAG.Point, TAG.Sensor, TAG.Energy, TAG.Usage],
                        "subclasses": {
                            "Electrical_Energy_Usage_Sensor": {
                                BRICK.hasQuantity: QUDTQK.ElectricEnergy,
                                "tags": [
                                    TAG.Point,
                                    TAG.Electric,
                                    TAG.Energy,
                                    TAG.Usage,
                                    TAG.Sensor,
                                ],
                            },
                            "Thermal_Energy_Usage_Sensor": {
                                BRICK.hasQuantity: QUDTQK.ThermalEnergy,
                                "tags": [
                                    TAG.Point,
                                    TAG.Thermal,
                                    TAG.Energy,
                                    TAG.Usage,
                                    TAG.Sensor,
                                ],
                            },
                        },
                    },
                    "Water_Usage_Sensor": {
                        BRICK.hasSubstance: BRICK.Water,
                        "tags": [TAG.Point, TAG.Sensor, TAG.Usage, TAG.Water],
                        BRICK.hasQuantity: QUDTQK.Volume,
                        "subclasses": {
                            "Hot_Water_Usage_Sensor": {
                                BRICK.hasSubstance: BRICK.Hot_Water,
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Usage,
                                    TAG.Hot,
                                    TAG.Water,
                                ],
                            },
                        },
                    },
                },
            },
            "Temperature_Sensor": {
                "tags": [TAG.Point, TAG.Sensor, TAG.Temperature],
                BRICK.hasQuantity: QUDTQK.Temperature,
                "subclasses": {
                    "Soil_Temperature_Sensor": {
                        BRICK.hasSubstance: BRICK.Soil,
                        "tags": [
                            TAG.Point,
                            TAG.Sensor,
                            TAG.Temperature,
                            TAG.Soil,
                        ],
                    },
                    "Natural_Gas_Temperature_Sensor": {
                        BRICK.hasSubstance: BRICK.Natural_Gas,
                        "tags": [
                            TAG.Point,
                            TAG.Sensor,
                            TAG.Temperature,
                            TAG.Natural,
                            TAG.Gas,
                        ],
                    },
                    "Heat_Sink_Temperature_Sensor": {
                        "tags": [TAG.Point, TAG.Sensor, TAG.Temperature, TAG.Heat_Sink]
                    },
                    "Air_Temperature_Sensor": {
                        "tags": [TAG.Point, TAG.Sensor, TAG.Temperature, TAG.Air],
                        BRICK.hasQuantity: QUDTQK.Temperature,
                        BRICK.hasSubstance: BRICK.Air,
                        "subclasses": {
                            "Supply_Air_Temperature_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Temperature,
                                    TAG.Air,
                                    TAG.Supply,
                                    TAG.Discharge,
                                ],
                                BRICK.hasQuantity: QUDTQK.Temperature,
                                BRICK.hasSubstance: [
                                    BRICK.Supply_Air,
                                    BRICK.Discharge_Air,
                                ],
                                "aliases": [BRICK["Discharge_Air_Temperature_Sensor"]],
                                "subclasses": {
                                    "Preheat_Supply_Air_Temperature_Sensor": {
                                        BRICK.ofProcess: BRICK.Preheat,
                                        BRICK.hasSubstance: BRICK.Supply_Air,
                                        "aliases": [
                                            BRICK[
                                                "Preheat_Discharge_Air_Temperature_Sensor"
                                            ]
                                        ],
                                        "tags": [
                                            TAG.Point,
                                            TAG.Preheat,
                                            TAG.Supply,
                                            TAG.Discharge,
                                            TAG.Air,
                                            TAG.Temperature,
                                            TAG.Sensor,
                                        ],
                                    }
                                },
                            },
                            "Underfloor_Air_Temperature_Sensor": {
                                BRICK.hasSubstance: BRICK.Air,
                                "tags": [
                                    TAG.Point,
                                    TAG.Underfloor,
                                    TAG.Air,
                                    TAG.Temperature,
                                    TAG.Sensor,
                                ],
                            },
                            "Zone_Air_Temperature_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Zone,
                                    TAG.Air,
                                    TAG.Temperature,
                                    TAG.Sensor,
                                ],
                                BRICK.hasQuantity: QUDTQK.Temperature,
                                BRICK.hasSubstance: BRICK.Zone_Air,
                                "subclasses": {
                                    "Average_Zone_Air_Temperature_Sensor": {
                                        BRICK.hasSubstance: BRICK.Zone_Air,
                                        "parents": [BRICK.Average_Sensor],
                                        "tags": [
                                            TAG.Point,
                                            TAG.Sensor,
                                            TAG.Temperature,
                                            TAG.Zone,
                                            TAG.Average,
                                            TAG.Air,
                                        ],
                                    },
                                    "Coldest_Zone_Air_Temperature_Sensor": {
                                        "tags": [
                                            TAG.Point,
                                            TAG.Coldest,
                                            TAG.Zone,
                                            TAG.Air,
                                            TAG.Temperature,
                                            TAG.Sensor,
                                        ],
                                    },
                                    "Warmest_Zone_Air_Temperature_Sensor": {
                                        "tags": [
                                            TAG.Point,
                                            TAG.Warmest,
                                            TAG.Zone,
                                            TAG.Air,
                                            TAG.Temperature,
                                            TAG.Sensor,
                                        ],
                                    },
                                },
                            },
                            "Exhaust_Air_Temperature_Sensor": {
                                BRICK.hasQuantity: QUDTQK.Temperature,
                                BRICK.hasSubstance: BRICK.Exhaust_Air,
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Temperature,
                                    TAG.Air,
                                    TAG.Exhaust,
                                ],
                            },
                            "Mixed_Air_Temperature_Sensor": {
                                BRICK.hasQuantity: QUDTQK.Temperature,
                                BRICK.hasSubstance: BRICK.Mixed_Air,
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Temperature,
                                    TAG.Air,
                                    TAG.Mixed,
                                ],
                            },
                            "Return_Air_Temperature_Sensor": {
                                BRICK.hasQuantity: QUDTQK.Temperature,
                                BRICK.hasSubstance: BRICK.Return_Air,
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Temperature,
                                    TAG.Air,
                                    TAG.Return,
                                ],
                            },
                            "Room_Air_Temperature_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Room,
                                    TAG.Air,
                                    TAG.Temperature,
                                    TAG.Sensor,
                                ],
                                BRICK.hasQuantity: QUDTQK.Temperature,
                                BRICK.hasSubstance: [BRICK.Air, BRICK.Room_Air],
                            },
                            "Outside_Air_Temperature_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Temperature,
                                    TAG.Air,
                                    TAG.Outside,
                                ],
                                BRICK.hasQuantity: QUDTQK.Temperature,
                                BRICK.hasSubstance: BRICK.Outside_Air,
                                "subclasses": {
                                    "Outside_Air_Temperature_Enable_Differential_Sensor": {
                                        "tags": [
                                            TAG.Point,
                                            TAG.Outside,
                                            TAG.Air,
                                            TAG.Temperature,
                                            TAG.Enable,
                                            TAG.Differential,
                                            TAG.Sensor,
                                        ],
                                        "subclasses": {
                                            "Low_Outside_Air_Temperature_Enable_Differential_Sensor": {
                                                "tags": [
                                                    TAG.Point,
                                                    TAG.Low,
                                                    TAG.Outside,
                                                    TAG.Air,
                                                    TAG.Temperature,
                                                    TAG.Enable,
                                                    TAG.Differential,
                                                    TAG.Sensor,
                                                ],
                                            },
                                        },
                                    },
                                    "Intake_Air_Temperature_Sensor": {
                                        "tags": [
                                            TAG.Point,
                                            TAG.Outside,
                                            TAG.Air,
                                            TAG.Temperature,
                                            TAG.Intake,
                                            TAG.Sensor,
                                        ],
                                    },
                                },
                            },
                        },
                    },
                    "Radiant_Panel_Temperature_Sensor": {
                        BRICK.ofEquipment: BRICK.Radiant_Panel,
                        "tags": [
                            TAG.Point,
                            TAG.Sensor,
                            TAG.Temperature,
                            TAG.Radiant,
                            TAG.Panel,
                        ],
                        "constraints": {
                            BRICK.isPointOf: [BRICK.Radiant_Panel],
                        },
                        "subclasses": {
                            "Inside_Face_Surface_Temperature_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Inside,
                                    TAG.Face,
                                    TAG.Surface,
                                    TAG.Temperature,
                                    TAG.Sensor,
                                ],
                            },
                            "Outside_Face_Surface_Temperature_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Outside,
                                    TAG.Face,
                                    TAG.Surface,
                                    TAG.Temperature,
                                    TAG.Sensor,
                                ],
                            },
                            "Embedded_Temperature_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Embedded,
                                    TAG.Temperature,
                                    TAG.Sensor,
                                ],
                                "subclasses": {
                                    "Core_Temperature_Sensor": {
                                        "tags": [
                                            TAG.Point,
                                            TAG.Core,
                                            TAG.Temperature,
                                            TAG.Sensor,
                                        ],
                                    },
                                },
                            },
                        },
                    },
                    "Water_Temperature_Sensor": {
                        "tags": [TAG.Point, TAG.Sensor, TAG.Temperature, TAG.Water],
                        BRICK.hasQuantity: QUDTQK.Temperature,
                        BRICK.hasSubstance: BRICK.Water,
                        "subclasses": {
                            "Water_Differential_Temperature_Sensor": {
                                BRICK.isDifferential: Literal(True),
                                "tags": [
                                    TAG.Point,
                                    TAG.Water,
                                    TAG.Differential,
                                    TAG.Temperature,
                                    TAG.Sensor,
                                ],
                                BRICK.hasQuantity: BRICK.Differential_Temperature,
                                BRICK.hasSubstance: BRICK.Water,
                                "subclasses": {
                                    "Hot_Water_Differential_Temperature_Sensor": {
                                        BRICK.hasSubstance: BRICK.Hot_Water,
                                        BRICK.isDifferential: Literal(True),
                                        "tags": [
                                            TAG.Point,
                                            TAG.Hot,
                                            TAG.Water,
                                            TAG.Differential,
                                            TAG.Temperature,
                                            TAG.Sensor,
                                        ],
                                    },
                                },
                            },
                            "Domestic_Hot_Water_Temperature_Sensor": {
                                BRICK.hasSubstance: BRICK.Domestic_Hot_Water,
                                "tags": [
                                    TAG.Point,
                                    TAG.Domestic,
                                    TAG.Hot,
                                    TAG.Water,
                                    TAG.Temperature,
                                    TAG.Sensor,
                                ],
                            },
                            "Heating_Hot_Water_Temperature_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Heating,
                                    TAG.Hot,
                                    TAG.Water,
                                    TAG.Temperature,
                                    TAG.Sensor,
                                ],
                                BRICK.hasQuantity: QUDTQK.Temperature,
                                BRICK.hasSubstance: BRICK.Heating_Hot_Water,
                            },
                            "Entering_Hot_Water_Temperature_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Temperature,
                                    TAG.Water,
                                    TAG.Hot,
                                    TAG.Entering,
                                ],
                                BRICK.hasQuantity: QUDTQK.Temperature,
                                BRICK.hasSubstance: BRICK.Entering_Hot_Water,
                                "subclasses": {
                                    "Entering_Domestic_Hot_Water_Temperature_Sensor": {
                                        BRICK.hasSubstance: BRICK.Entering_Domestic_Hot_Water,
                                        "tags": [
                                            TAG.Point,
                                            TAG.Domestic,
                                            TAG.Hot,
                                            TAG.Water,
                                            TAG.Entering,
                                            TAG.Temperature,
                                            TAG.Sensor,
                                        ],
                                        "parents": [
                                            BRICK.Domestic_Hot_Water_Temperature_Sensor
                                        ],
                                    },
                                    "Entering_Heating_Hot_Water_Temperature_Sensor": {
                                        "tags": [
                                            TAG.Point,
                                            TAG.Heating,
                                            TAG.Hot,
                                            TAG.Water,
                                            TAG.Entering,
                                            TAG.Temperature,
                                            TAG.Sensor,
                                        ],
                                        BRICK.hasQuantity: QUDTQK.Temperature,
                                        BRICK.hasSubstance: BRICK.Entering_Heating_Hot_Water,
                                        "parents": [
                                            BRICK.Heating_Hot_Water_Temperature_Sensor
                                        ],
                                    },
                                    "Entering_Building_Hot_Water_Temperature_Sensor": {
                                        "tags": [
                                            TAG.Point,
                                            TAG.Building,
                                            TAG.Hot,
                                            TAG.Water,
                                            TAG.Entering,
                                            TAG.Temperature,
                                            TAG.Sensor,
                                        ],
                                        BRICK.hasQuantity: QUDTQK.Temperature,
                                        BRICK.hasSubstance: BRICK.Entering_Building_Hot_Water,
                                        "parents": [
                                            BRICK.Entering_Heating_Hot_Water_Temperature_Sensor
                                        ],
                                    },
                                    "Entering_District_Hot_Water_Temperature_Sensor": {
                                        "tags": [
                                            TAG.Point,
                                            TAG.District,
                                            TAG.Hot,
                                            TAG.Water,
                                            TAG.Entering,
                                            TAG.Temperature,
                                            TAG.Sensor,
                                        ],
                                        BRICK.hasQuantity: QUDTQK.Temperature,
                                        BRICK.hasSubstance: BRICK.Entering_District_Hot_Water,
                                        "parents": [
                                            BRICK.Entering_Heating_Hot_Water_Temperature_Sensor
                                        ],
                                    },
                                    "Entering_High_Temperature_Hot_Water_Temperature_Sensor": {
                                        BRICK.hasSubstance: BRICK.Entering_High_Temperature_Hot_Water,
                                        "tags": [
                                            TAG.Point,
                                            TAG.High,
                                            TAG.Temperature,
                                            TAG.Hot,
                                            TAG.Water,
                                            TAG.Entering,
                                            TAG.Temperature,
                                            TAG.Sensor,
                                        ],
                                    },
                                    "Entering_Medium_Temperature_Hot_Water_Temperature_Sensor": {
                                        BRICK.hasSubstance: BRICK.Entering_Medium_Temperature_Hot_Water,
                                        "tags": [
                                            TAG.Point,
                                            TAG.Medium,
                                            TAG.Temperature,
                                            TAG.Hot,
                                            TAG.Water,
                                            TAG.Entering,
                                            TAG.Temperature,
                                            TAG.Sensor,
                                        ],
                                    },
                                },
                            },
                            "Leaving_Hot_Water_Temperature_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Temperature,
                                    TAG.Water,
                                    TAG.Hot,
                                    TAG.Leaving,
                                ],
                                BRICK.hasQuantity: QUDTQK.Temperature,
                                BRICK.hasSubstance: BRICK.Leaving_Hot_Water,
                                "subclasses": {
                                    "Leaving_Domestic_Hot_Water_Temperature_Sensor": {
                                        BRICK.hasSubstance: BRICK.Leaving_Domestic_Hot_Water,
                                        "tags": [
                                            TAG.Point,
                                            TAG.Domestic,
                                            TAG.Hot,
                                            TAG.Water,
                                            TAG.Leaving,
                                            TAG.Temperature,
                                            TAG.Sensor,
                                        ],
                                        "parents": [
                                            BRICK.Domestic_Hot_Water_Temperature_Sensor
                                        ],
                                    },
                                    "Leaving_Heating_Hot_Water_Temperature_Sensor": {
                                        "tags": [
                                            TAG.Point,
                                            TAG.Heating,
                                            TAG.Hot,
                                            TAG.Water,
                                            TAG.Leaving,
                                            TAG.Temperature,
                                            TAG.Sensor,
                                        ],
                                        BRICK.hasQuantity: QUDTQK.Temperature,
                                        BRICK.hasSubstance: BRICK.Leaving_Heating_Hot_Water,
                                        "parents": [
                                            BRICK.Heating_Hot_Water_Temperature_Sensor
                                        ],
                                    },
                                    "Leaving_Building_Hot_Water_Temperature_Sensor": {
                                        "tags": [
                                            TAG.Point,
                                            TAG.Building,
                                            TAG.Hot,
                                            TAG.Water,
                                            TAG.Leaving,
                                            TAG.Temperature,
                                            TAG.Sensor,
                                        ],
                                        BRICK.hasQuantity: QUDTQK.Temperature,
                                        BRICK.hasSubstance: BRICK.Leaving_Building_Hot_Water,
                                        "parents": [
                                            BRICK.Leaving_Heating_Hot_Water_Temperature_Sensor
                                        ],
                                    },
                                    "Leaving_District_Hot_Water_Temperature_Sensor": {
                                        "tags": [
                                            TAG.Point,
                                            TAG.District,
                                            TAG.Hot,
                                            TAG.Water,
                                            TAG.Leaving,
                                            TAG.Temperature,
                                            TAG.Sensor,
                                        ],
                                        BRICK.hasQuantity: QUDTQK.Temperature,
                                        BRICK.hasSubstance: BRICK.Leaving_District_Hot_Water,
                                        "parents": [
                                            BRICK.Leaving_Heating_Hot_Water_Temperature_Sensor
                                        ],
                                    },
                                    "Leaving_High_Temperature_Hot_Water_Temperature_Sensor": {
                                        BRICK.hasSubstance: BRICK.Leaving_High_Temperature_Hot_Water,
                                        "tags": [
                                            TAG.Point,
                                            TAG.High,
                                            TAG.Temperature,
                                            TAG.Hot,
                                            TAG.Water,
                                            TAG.Leaving,
                                            TAG.Temperature,
                                            TAG.Sensor,
                                        ],
                                    },
                                    "Leaving_Medium_Temperature_Hot_Water_Temperature_Sensor": {
                                        BRICK.hasSubstance: BRICK.Leaving_Medium_Temperature_Hot_Water,
                                        "tags": [
                                            TAG.Point,
                                            TAG.Medium,
                                            TAG.Temperature,
                                            TAG.Hot,
                                            TAG.Water,
                                            TAG.Leaving,
                                            TAG.Temperature,
                                            TAG.Sensor,
                                        ],
                                    },
                                },
                            },
                            "Return_Hot_Water_Temperature_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Temperature,
                                    TAG.Water,
                                    TAG.Hot,
                                    TAG.Return,
                                ],
                                BRICK.hasQuantity: QUDTQK.Temperature,
                                BRICK.hasSubstance: BRICK.Return_Hot_Water,
                            },
                            "Supply_Hot_Water_Temperature_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Temperature,
                                    TAG.Water,
                                    TAG.Hot,
                                    TAG.Supply,
                                ],
                                BRICK.hasQuantity: QUDTQK.Temperature,
                                BRICK.hasSubstance: BRICK.Supply_Hot_Water,
                            },
                            "Chilled_Water_Temperature_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Temperature,
                                    TAG.Water,
                                    TAG.Chilled,
                                ],
                                BRICK.hasQuantity: QUDTQK.Temperature,
                                BRICK.hasSubstance: BRICK.Chilled_Water,
                                "subclasses": {
                                    "Chilled_Water_Differential_Temperature_Sensor": {
                                        BRICK.isDifferential: Literal(True),
                                        BRICK.hasQuantity: BRICK.Differential_Temperature,
                                        BRICK.hasSubstance: BRICK.Chilled_Water,
                                        "tags": [
                                            TAG.Point,
                                            TAG.Chilled,
                                            TAG.Water,
                                            TAG.Differential,
                                            TAG.Temperature,
                                            TAG.Sensor,
                                        ],
                                        "parents": [
                                            BRICK.Water_Differential_Temperature_Sensor
                                        ],
                                    },
                                    "Differential_Entering_Leaving_Water_Temperature_Sensor": {
                                        BRICK.isDifferential: Literal(True),
                                        "tags": [
                                            TAG.Point,
                                            TAG.Sensor,
                                            TAG.Temperature,
                                            TAG.Water,
                                            TAG.Chilled,
                                            TAG.Leaving,
                                            TAG.Entering,
                                            TAG.Differential,
                                        ],
                                        BRICK.hasSubstance: [
                                            BRICK.Leaving_Chilled_Water,
                                            BRICK.Entering_Chilled_Water,
                                        ],
                                        BRICK.hasQuantity: QUDTQK.Temperature,
                                    },
                                    "Entering_Chilled_Water_Temperature_Sensor": {
                                        "tags": [
                                            TAG.Point,
                                            TAG.Sensor,
                                            TAG.Temperature,
                                            TAG.Water,
                                            TAG.Chilled,
                                            TAG.Entering,
                                        ],
                                        BRICK.hasQuantity: QUDTQK.Temperature,
                                        BRICK.hasSubstance: BRICK.Entering_Chilled_Water,
                                    },
                                    "Leaving_Chilled_Water_Temperature_Sensor": {
                                        "tags": [
                                            TAG.Point,
                                            TAG.Sensor,
                                            TAG.Temperature,
                                            TAG.Water,
                                            TAG.Chilled,
                                            TAG.Leaving,
                                        ],
                                        BRICK.hasQuantity: QUDTQK.Temperature,
                                        BRICK.hasSubstance: BRICK.Leaving_Chilled_Water,
                                    },
                                    "Return_Chilled_Water_Temperature_Sensor": {
                                        "tags": [
                                            TAG.Point,
                                            TAG.Sensor,
                                            TAG.Temperature,
                                            TAG.Water,
                                            TAG.Chilled,
                                            TAG.Return,
                                        ],
                                        BRICK.hasQuantity: QUDTQK.Temperature,
                                        BRICK.hasSubstance: BRICK.Return_Chilled_Water,
                                    },
                                    "Supply_Chilled_Water_Temperature_Sensor": {
                                        "tags": [
                                            TAG.Point,
                                            TAG.Sensor,
                                            TAG.Temperature,
                                            TAG.Water,
                                            TAG.Chilled,
                                            TAG.Supply,
                                        ],
                                        BRICK.hasQuantity: QUDTQK.Temperature,
                                        BRICK.hasSubstance: BRICK.Supply_Chilled_Water,
                                    },
                                },
                            },
                            "Entering_Water_Temperature_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Temperature,
                                    TAG.Water,
                                    TAG.Entering,
                                ],
                                BRICK.hasQuantity: QUDTQK.Temperature,
                                BRICK.hasSubstance: BRICK.Entering_Water,
                            },
                            "Leaving_Water_Temperature_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Temperature,
                                    TAG.Water,
                                    TAG.Leaving,
                                ],
                                BRICK.hasQuantity: QUDTQK.Temperature,
                                BRICK.hasSubstance: BRICK.Leaving_Water,
                                "subclasses": {
                                    "Ice_Tank_Leaving_Water_Temperature_Sensor": {
                                        # TODO(Brick 2.0): BRICK.ofEquipment: BRICK.Ice_Tank,  # Ice_Tank is not defined in Brick yet
                                        BRICK.hasSubstance: BRICK.Leaving_Water,
                                        "tags": [
                                            TAG.Point,
                                            TAG.Ice,
                                            TAG.Tank,
                                            TAG.Leaving,
                                            TAG.Water,
                                            TAG.Temperature,
                                            TAG.Sensor,
                                        ],
                                    },
                                    "Heat_Exchanger_Leaving_Water_Temperature_Sensor": {
                                        BRICK.ofEquipment: BRICK.Heat_Exchanger,
                                        BRICK.hasSubstance: BRICK.Leaving_Water,
                                        "tags": [
                                            TAG.Point,
                                            TAG.Ice,
                                            TAG.Tank,
                                            TAG.Leaving,
                                            TAG.Water,
                                            TAG.Temperature,
                                            TAG.Sensor,
                                        ],
                                    },
                                },
                            },
                            "Return_Water_Temperature_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Temperature,
                                    TAG.Water,
                                    TAG.Return,
                                ],
                                BRICK.hasQuantity: QUDTQK.Temperature,
                                BRICK.hasSubstance: BRICK.Return_Water,
                            },
                            "Supply_Water_Temperature_Sensor": {
                                "tags": [
                                    TAG.Point,
                                    TAG.Sensor,
                                    TAG.Temperature,
                                    TAG.Water,
                                    TAG.Supply,
                                ],
                                BRICK.hasQuantity: QUDTQK.Temperature,
                                BRICK.hasSubstance: BRICK.Supply_Water,
                            },
                            "Collection_Basin_Water_Temperature_Sensor": {
                                BRICK.hasQuantity: QUDTQK.Temperature,
                                BRICK.hasSubstance: BRICK.Collection_Basin_Water,
                                "tags": [
                                    TAG.Collection,
                                    TAG.Basin,
                                    TAG.Water,
                                    TAG.Temperature,
                                    TAG.Sensor,
                                    TAG.Point,
                                ],
                            },
                            "Condenser_Water_Temperature_Sensor": {
                                BRICK.hasQuantity: QUDTQK.Temperature,
                                BRICK.hasSubstance: BRICK.Condenser_Water,
                                "tags": [
                                    TAG.Condenser,
                                    TAG.Water,
                                    TAG.Temperature,
                                    TAG.Sensor,
                                    TAG.Point,
                                ],
                                "subclasses": {
                                    "Leaving_Condenser_Water_Temperature_Sensor": {
                                        BRICK.hasQuantity: QUDTQK.Temperature,
                                        BRICK.hasSubstance: BRICK.Leaving_Condenser_Water,
                                        "tags": [
                                            TAG.Leaving,
                                            TAG.Condenser,
                                            TAG.Water,
                                            TAG.Temperature,
                                            TAG.Sensor,
                                            TAG.Point,
                                        ],
                                    },
                                    "Entering_Condenser_Water_Temperature_Sensor": {
                                        BRICK.hasQuantity: QUDTQK.Temperature,
                                        BRICK.hasSubstance: BRICK.Entering_Condenser_Water,
                                        "tags": [
                                            TAG.Entering,
                                            TAG.Condenser,
                                            TAG.Water,
                                            TAG.Temperature,
                                            TAG.Sensor,
                                            TAG.Point,
                                        ],
                                    },
                                },
                            },
                        },
                    },
                    "Air_Wet_Bulb_Temperature_Sensor": {
                        BRICK.hasQuantity: QUDTQK.WetBulbTemperature,
                        BRICK.hasSubstance: BRICK.Air,
                        "parents": [BRICK.Air_Temperature_Sensor],
                        "tags": [
                            TAG.Air,
                            TAG.Wet,
                            TAG.Bulb,
                            TAG.Temperature,
                            TAG.Sensor,
                            TAG.Point,
                        ],
                        "subclasses": {
                            "Outside_Air_Wet_Bulb_Temperature_Sensor": {
                                BRICK.hasQuantity: QUDTQK.WetBulbTemperature,
                                BRICK.hasSubstance: BRICK.Outside_Air,
                                "parents": [BRICK.Outside_Air_Temperature_Sensor],
                                "tags": [
                                    TAG.Outside,
                                    TAG.Air,
                                    TAG.Wet,
                                    TAG.Bulb,
                                    TAG.Temperature,
                                    TAG.Sensor,
                                    TAG.Point,
                                ],
                            },
                        },
                    },
                },
            },
        },
    },
}
