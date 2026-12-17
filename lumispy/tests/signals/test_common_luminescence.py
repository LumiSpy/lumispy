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
import pytest

from lumispy.signals import LumiSpectrum, LumiTransientSpectrum


class TestCommonLumi:
    # Deprecated, to be removed for v1.0 release
    def test_crop_edges_deprecated(self):
        s1 = LumiSpectrum(np.ones((10, 10, 10)))
        with pytest.warns(
            DeprecationWarning,
            match="The ``crop_px`` parameter is deprecated; use ``crop_range`` instead.",
        ):
            s2 = s1.crop_edges(crop_px=1)
        assert s2.axes_manager.navigation_shape[0] == 8
        assert s2.axes_manager.navigation_shape[1] == 8

    def test_crop_edges_with_crop_range_tuple(self):
        s = LumiSpectrum(np.ones((10, 10, 10)))
        s_cropped = s.crop_edges(crop_range=(1, 2))
        assert s_cropped.axes_manager.navigation_shape == (8, 6)

    def test_remove_negative(self):
        s1 = LumiSpectrum(np.random.random((10, 10, 10))) - 0.3
        s2 = LumiTransientSpectrum(np.random.random((10, 10, 10, 10))) - 0.3
        s3 = LumiTransientSpectrum(np.random.random((10, 10, 10, 10))) - 0.3
        s1a = s1.remove_negative(inplace=False)
        s2a = s2.remove_negative(inplace=False)
        s3a = s3.remove_negative(basevalue=0.1)
        assert s3a.metadata.Signal.negative_removed
        assert np.all(s1a.data[s1 <= 0] == 1)
        assert np.all(s2a.data[s2 <= 0] == 1)
        assert np.all(s3a.data[s3 <= 0] == 0.1)
        s1.remove_negative(inplace=True)
        s2.remove_negative(inplace=True)
        s3.remove_negative(basevalue=0.1, inplace=True)
        assert s1 == s1a
        assert s2 == s2a
        assert s3 == s3a

    def test_scale_by_exposure(self):
        s1 = LumiSpectrum(np.ones((10, 10, 10)))
        s2 = LumiTransientSpectrum(np.ones((10, 10, 10, 10)))
        s2.axes_manager.signal_axes[-1].units = "ns"
        s2.axes_manager.signal_axes[0].units = "nm"
        s4 = LumiSpectrum(np.ones((10)))
        s2.metadata.set_item("Acquisition_instrument.Detector.integration_time", 2)
        s2.metadata.set_item("Signal.quantity", "Intensity (Counts)")
        s4.metadata.set_item("Signal.quantity", "Intensity (counts)")
        s1a = s1.scale_by_exposure(integration_time=4)
        s2a = s2.scale_by_exposure()
        s4a = s4.scale_by_exposure(integration_time=0.1)
        assert np.all(s1a.data == 0.25)
        assert np.all(s2a.data == 0.5)
        assert np.all(s4a.data == 10)
        assert s2a.metadata.Signal.quantity == "Intensity (Counts/s)"
        assert s4a.metadata.Signal.quantity == "Intensity (counts/s)"
        assert s4a.metadata.Signal.scaled
        s1.scale_by_exposure(integration_time=4, inplace=True)
        s2.scale_by_exposure(inplace=True)
        s4.scale_by_exposure(integration_time=0.1, inplace=True)
        assert s1 == s1a
        assert s2 == s2a
        assert s4 == s4a
        assert s2.metadata.Signal.quantity == "Intensity (Counts/s)"
        assert s4.metadata.Signal.quantity == "Intensity (counts/s)"
        # Test for errors
        s4 = LumiSpectrum(np.ones((10)))
        s4.normalize(inplace=True)
        with pytest.raises(AttributeError, match="Data was normalized and"):
            s4.scale_by_exposure(inplace=True, integration_time=0.5)
        s5 = LumiSpectrum(np.ones((10)))
        with pytest.raises(AttributeError, match="not included in the"):
            s5.scale_by_exposure(inplace=True)
        s5.scale_by_exposure(inplace=True, integration_time=0.5)
        with pytest.raises(AttributeError, match="Data was already scaled."):
            s5.scale_by_exposure(inplace=True, integration_time=0.5)
        # Deprecation test for exposure argument
        s6 = LumiSpectrum(np.ones((10)))
        with pytest.warns(DeprecationWarning, match="removed in LumiSpy 1.0"):
            s6.scale_by_exposure(inplace=True, exposure=0.5)
            assert np.all(s6.data == 2)

    def test_normalize(self):
        s1 = LumiSpectrum(np.random.random((10, 10, 10))) * 2
        s2 = LumiTransientSpectrum(np.random.random((10, 10, 10, 10))) * 2
        s2.axes_manager.signal_axes[-1].units = "ps"
        s2.axes_manager.signal_axes[0].units = "nm"
        s3 = LumiSpectrum(np.random.random((10, 10))) * 2
        s4 = LumiSpectrum(np.random.random((10))) * 2
        s4.metadata.set_item("Signal.quantity", "Intensity (counts)")
        s1a = s1.normalize()
        s2a = s2.normalize()
        s3a = s3.normalize()
        s4a = s4.normalize()
        assert s1a.max(axis=[0, 1, 2]).data[0] == 1
        assert s2a.max(axis=[0, 1, 2, 3]).data[0] == 1
        assert s3a.max(axis=[0, 1]).data[0] == 1
        assert s4a.max(axis=[0]).data[0] == 1
        assert s4a.metadata.Signal.quantity == "Normalized intensity"
        assert s4a.metadata.Signal.normalized
        s1a = s1.normalize(element_wise=True)
        s2a = s2.normalize(element_wise=True)
        s3a = s3.normalize(element_wise=True)
        s4a = s4.normalize(element_wise=True)
        assert np.all(s1a.max(axis=[2]).data[0] == 1)
        assert np.all(s2a.max(axis=[3]).data[0] == 1)
        assert np.all(s3a.max(axis=[1]).data[0] == 1)
        assert s4a.max(axis=[0]).data[0] == 1
        s1a = s1.normalize(pos=3)
        s2a = s2.normalize(pos=3, element_wise=True)
        s3a = s3.normalize(pos=3, element_wise=True)
        s4a = s4.normalize(pos=3)
        assert s1a.isig[3].max().data[0] == 1
        assert np.all(s2a.isig[3] == 1)
        assert np.all(s3a.isig[3] == 1)
        assert s4a.isig[3].data == 1
        s1.normalize(pos=3, inplace=True)
        s2.normalize(pos=3, element_wise=True, inplace=True)
        s3.normalize(pos=3, element_wise=True, inplace=True)
        s4.normalize(pos=3, inplace=True)
        assert s1a == s1
        assert s2a == s2
        assert s3a == s3
        assert s4a == s4
        assert s4.metadata.Signal.quantity == "Normalized intensity"
        with pytest.warns(UserWarning, match="Data was"):
            s1.normalize(inplace=True)

    test_data = [
        ([[1, 2]], [2, 1], [[2, 2]], [[2, 0.5]]),
        ([[1, 2]], [1, 2], [[1, 4]], [[1, 1]]),
        ([[1, 2], [4, 8]], [0.5, 0.5], [[0.5, 1], [2, 4]], [[0.5, 0.25], [0.125, 0.0625]]),
    ]

    @pytest.mark.parametrize("s, ref, exp1, exp2", test_data)
    def testspectral_response_correction(self, s, ref, exp1, exp2):
        s = LumiSpectrum(s)
        ref = LumiSpectrum(ref)
        result = s.spectral_response_correction(ref)
        assert np.allclose(result.data, LumiSpectrum(exp1).data)

    @pytest.mark.parametrize("s, ref, exp1, exp2", test_data)
    def testcalculate_spectral_response(self, s, ref, exp1, exp2):
        s = LumiSpectrum(s)
        ref = LumiSpectrum(ref)
        result = s.calculate_spectral_response(ref)
        assert np.allclose(result.data, LumiSpectrum(exp2).data)

    @pytest.mark.parametrize("s, ref, exp1, exp2", test_data)
    def testspectral_response_correction_inplace(self, s, ref, exp1, exp2):
        s = LumiSpectrum(s)
        ref = LumiSpectrum(ref)
        s.spectral_response_correction(ref, inplace=True)
        assert np.allclose(s.data, LumiSpectrum(exp1).data)

    def test_spectral_response_same_size_shifted_axes(self):
        sig = LumiSpectrum(np.ones(5))
        ref = LumiSpectrum(np.arange(1., 6.))
        ref.axes_manager.signal_axes[0].offset = 0.5
        with pytest.warns(UserWarning, match="cropped"):
            sig.spectral_response_correction(ref, inplace=True)
        np.testing.assert_array_equal(sig.axes_manager.signal_axes[0].axis, [1, 2, 3, 4])
        np.testing.assert_allclose(sig.data, [1.5, 2.5, 3.5, 4.5])

    def test_spectral_response_without_overlap(self):
        signal = LumiSpectrum(np.ones(5))
        reference = LumiSpectrum(np.ones(5))
        reference.axes_manager.signal_axes[0].offset = 10
        with pytest.raises(ValueError, match="does not overlap"):
            signal.spectral_response_correction(reference, inplace=True)
        np.testing.assert_array_equal(
            signal.axes_manager.signal_axes[0].axis, np.arange(5)
        )
        np.testing.assert_array_equal(signal.data, np.ones(5))

    def test_spectral_response_warns_when_cropped(self):
        s = LumiSpectrum(np.arange(10, dtype=float))
        ref = LumiSpectrum(np.ones(6, dtype=float))

        with pytest.warns(UserWarning, match="the signal is cropped"):
            result = s.spectral_response_correction(ref)

        assert np.allclose(result.data, np.arange(0, 5, dtype=float))

    def test_spectral_response_correction_lumitransientspectrum(self):
        ax0 = {"name": "Time", "units": "ps", "size": 10}
        ax1 = {"name": "Wavelength", "units": "nm", "size": 20}
        s = LumiTransientSpectrum(
            np.ones_like(10 * 20, shape=(10, 20)),
            axes=[ax0, ax1],
        )
        ref = LumiSpectrum(np.ones_like(20, shape=(20)) * 2)

        result = s.spectral_response_correction(ref)

        assert np.allclose(result.data, np.ones_like(10 * 20, shape=(10, 20)) * 2)


@pytest.mark.parametrize("inplace", [False, True])
def test_response_on_measured_axis(inplace):
    measured = LumiSpectrum(np.array([2., 4., 8.]))
    measured.axes_manager.signal_axes[0].offset = 0.5
    standard = LumiSpectrum(np.array([10., 20., 30., 40.]))
    result = measured.calculate_spectral_response(standard, inplace=inplace)
    np.testing.assert_allclose(result.data, [7.5, 6.25, 4.375])
    np.testing.assert_allclose(result.axes_manager.signal_axes[0].axis, [0.5, 1.5, 2.5])
    if inplace:
        assert result is measured
    else:
        np.testing.assert_array_equal(measured.data, [2., 4., 8.])
