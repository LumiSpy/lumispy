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

import warnings
import hyperspy.api as hs

from pathlib import Path


def _resolve_dir():
    """Returns the absolute path to this file's directory."""
    return Path(__file__).resolve().parent


def asymmetric_peak_map():
    """Load an exemplary dataset containing a 2d map of spectra with a broad, asymmetric peak at all points. The data contains a background and some of the spectra contain spikes.

    Returns
    -------
    :py:class:`~hyperspy._signals.signal.Signal1D`
    """
    file_path = _resolve_dir().joinpath("asymmetric_peak_map.hspy")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", category=UserWarning)
        return hs.load(file_path, mode="r", reader="hspy")


def ingan_hyperspectral_map():
    """Load an InGaN cathodoluminescence spectrum image.

    The map contains 20 × 20 spectra with 334 wavelength channels.

    Returns
    -------
    :py:class:`~lumispy.signals.CLSpectrum`
    """
    file_path = _resolve_dir().joinpath("ingan_hyperspectral_map.hspy")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", category=UserWarning)
        return hs.load(file_path, mode="r", reader="hspy")


def nanoparticles():
    """Load an exemplary dataset containing a 2d map of spectra with one peak that is not present at all positions of the map. The spectra contain a lot of noise.

    Returns
    -------
    :py:class:`~hyperspy._signals.signal.Signal1D`
    """
    file_path = _resolve_dir().joinpath("nanoparticles.hspy")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", category=UserWarning)
        return hs.load(file_path, mode="r", reader="hspy")


def ingan_transient_map():
    """Load a time-resolved luminescence map of InGaN.

    The dataset contains 30 x 30 navigation positions and 525 time points.
    The time axis is calibrated in ns.

    Returns
    -------
    :py:class:`~lumispy.signals.LumiTransient`
    """
    file_path = _resolve_dir().joinpath("InGaN_transient_map.hspy")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", category=UserWarning)
        return hs.load(file_path, mode="r", reader="hspy")


def gaassb_streak_image():
    """Load a time-resolved spectrum of a Ga(As,Sb) nanowire.

    The streak image has a wavelength axis in nm and a time axis in ps.

    Returns
    -------
    :py:class:`~lumispy.signals.LumiTransientSpectrum`
    """
    return hs.load(_resolve_dir() / "GaAsSb_streak_image.hspy")
