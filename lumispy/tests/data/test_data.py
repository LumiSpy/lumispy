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


def test_Al_transition_radiation():
    spectrum = lum.data.Al_transition_radiation()
    assert isinstance(spectrum, lum.signals.LumiSpectrum)
    wavelength = spectrum.axes_manager.signal_axes[0]
    assert wavelength.size == 2048
    assert wavelength.units == "nm"
    assert 127 < wavelength.low_value < 128
    assert 872 < wavelength.high_value < 873
    assert spectrum.metadata.Acquisition_instrument.SEM.beam_energy == 20
