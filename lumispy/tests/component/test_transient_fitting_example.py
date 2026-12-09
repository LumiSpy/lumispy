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

import numpy as np

import lumispy as lum
from lumispy.components import ConvGaussExp


def test_ingan_transient_fit():
    s = lum.data.ingan_transient_map().mean()
    model = s.create_model()
    decay = ConvGaussExp(height=450, t0=2.64, sigma=0.035, tau=0.10)
    model.append(decay)

    decay.t0.bmin = 2.55
    decay.t0.bmax = 2.75
    decay.sigma.bmin = 0.005
    decay.sigma.bmax = 0.15
    decay.tau.bmin = 0.005
    decay.tau.bmax = 0.5

    model.fit(bounded=True)

    assert 0.08 < decay.tau.value < 0.11
    assert 0.02 < decay.sigma.value < 0.05
    residual = s.data - model.as_signal().data
    assert np.sqrt(np.mean(residual**2)) < 0.02 * np.max(s.data)
