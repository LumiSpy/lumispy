# -*- coding: utf-8 -*-
# Copyright 2019-2026 The LumiSpy developers
#
# This file is part of LumiSpy.
#
# LumiSpy is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the license, or
# (at your option) any later version.
#
# LumiSpy is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with LumiSpy. If not, see <https://www.gnu.org/licenses/#GPL>.

from .axes import (
    axis2eV,
    data2eV,
    var2eV,
    axis2invcm,
    data2invcm,
    var2invcm,
    axis2nm,
    data2nm,
    var2nm,
    solve_grating_equation,
    invcm2eV,
    eV2invcm,
)

from .signals import (
    com,
)

__all__ = [
    "axis2eV",
    "data2eV",
    "var2eV",
    "axis2invcm",
    "data2invcm",
    "var2invcm",
    "axis2nm",
    "data2nm",
    "var2nm",
    "solve_grating_equation",
    "com",
    "invcm2eV",
    "eV2invcm",
]

def __dir__():
    return sorted(__all__)
