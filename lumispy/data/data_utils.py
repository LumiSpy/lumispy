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


def AlN_spectrum():
    """Load an experimental AlN spectrum image with two navigation dimensions.

    Returns
    -------
    :py:class:`~lumispy.signals.LumiSpectrum`
    """
    file_path = _resolve_dir().joinpath("AlN_spectrum.hspy")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", category=UserWarning)
        return hs.load(file_path, mode="r", reader="hspy")


def AlN_background():
    """Load the measured AlN dark background as a single spectrum.

    Returns
    -------
    :py:class:`~lumispy.signals.LumiSpectrum`
    """
    file_path = _resolve_dir().joinpath("AlN_background.hspy")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", category=UserWarning)
        return hs.load(file_path, mode="r", reader="hspy")


def Al_transition_radiation():
    """Load a 20 keV aluminium transition-radiation spectrum in detector counts."""
    return hs.load(_resolve_dir() / "Al_transition-radiation.hspy")
