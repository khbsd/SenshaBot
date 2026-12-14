import re
from enum import Enum


class MetricUnits:
    # enums
    # "E" for "enum" + first letter of unit type
    class Scale(Enum):
        mili = -3
        centi = -2
        deci = -1
        base = 0
        kilo = 3

    class Dist(Enum):
        mm = 0
        cm = 1
        dm = 2
        m = 3
        km = 4

    class Temp(Enum):
        c = 0
        k = 1

    class Weight(Enum):
        mg = 0
        cg = 1
        dg = 2
        g = 3
        kg = 4


class Measurement:
    def __init__(self, value: float, unit: str) -> None:
        self.value: float = value
        self.unit: str = unit
        self.scale: MetricUnits.Scale = self.get_scale()
        self.target: MetricUnits.Dist | MetricUnits.Temp | MetricUnits.Weight = (
            self.get_target()
        )

    def get_scale(self) -> EScale:
        if len(self.unit) > 1:
            s = self.unit[0]
            for scale in MetricUnits.Scale:
                if scale.name[0] == s:
                    return scale

        return MetricUnits.Scale.base

    def get_target(self) -> MetricUnits.Dist | MetricUnits.Temp | MetricUnits.Weight:
        target_list = [MetricUnits.Dist, MetricUnits.Temp, MetricUnits.Weight]

        for e in target_list:
            for name in e:
                if self.unit[-1].lower() == name.name:
                    return name

        return MetricUnits.Dist.m


class Metric:
    def __init__(self):
        self.re: re.Pattern = re.compile(
            r"(?P<amount>[\d]+[.,]*[\d]*)[\s]*(?P<unit>[acdEfhkMmnPpRrTQqYyZzμ]*[mkcgf]+)"
        )

    def parser(self, text: str) -> Measurement | None:
        m = self.re.match(text.lower())
        if m:
            value = m.group("amount").replace(",", ".")
            value = float(value)
            unit = m.group("unit")
            return Measurement(value, unit)
        return None


t_list = ["45g", "23.5 cm", "768,43kM", "67,765 mg", "54c", "23k"]

for t in t_list:
    m = Metric().parser(t)
    if m is not None:
        print(t, m.scale, m.target, m.unit, m.value)
