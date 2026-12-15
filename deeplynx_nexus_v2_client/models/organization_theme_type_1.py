# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from enum import Enum


class OrganizationThemeType1(str, Enum):
    DEFAULT = "Default"
    EMERALD = "Emerald"
    NORD = "Nord"
    NRIC = "Nric"
    RON = "Ron"

    def __str__(self) -> str:
        return str(self.value)
