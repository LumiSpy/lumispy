# -*- coding: utf-8 -*-
# Copyright 2019-2025 The LumiSpy developers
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

import lumispy as lum


def test_asymmetric_peak_map():
    s = lum.data.asymmetric_peak_map()
    assert isinstance(s, lum.signals.CLSpectrum)
    assert s.axes_manager.navigation_dimension == 2
    assert s._signal_type == "CL"


def test_ingan_hyperspectral_map():
    s = lum.data.ingan_hyperspectral_map()
    assert s.data.shape == (20, 20, 334)
    assert s.axes_manager.signal_axes[0].units == "nm"
    assert isinstance(s, lum.signals.CLSpectrum)
    assert s.axes_manager.navigation_dimension == 2
    assert s._signal_type == "CL"


def test_nanoparticles():
    s = lum.data.nanoparticles()
    assert isinstance(s, lum.signals.CLSEMSpectrum)
    assert s.axes_manager.navigation_dimension == 2
    assert s._signal_type == "CL_SEM"


def test_ingan_transient_map():
    s = lum.data.ingan_transient_map()
    assert isinstance(s, lum.signals.LumiTransient)
    assert s.axes_manager.navigation_dimension == 2
    assert s.axes_manager.signal_dimension == 1
    assert s._signal_type == "Transient"
    assert s.data.shape == (30, 30, 525)
    assert s.axes_manager.signal_axes[0].units == "ns"


def test_gaassb_streak_image():
    streak = lum.data.gaassb_streak_image()
    assert isinstance(streak, lum.signals.LumiTransientSpectrum)
    assert streak.data.shape == (269, 672)
    assert [a.units for a in streak.axes_manager.signal_axes] == ["nm", "ps"]
