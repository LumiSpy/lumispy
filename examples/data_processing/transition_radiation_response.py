"""
Correct a luminescence spectrum using transition radiation
==========================================================

Use transition radiation (TR) from aluminium to correct for the relative
spectral sensitivity of a cathodoluminescence setup. The calibration and
sample spectra must be acquired with matching optical components and settings.
"""

# %%
# Start with the raw Al spectrum measured at 20 kV. The dashed line marks
# the nominal electronic offset of about 300 counts per channel for this acquisition.
import hyperspy.api as hs
import lumispy as lum
import matplotlib.pyplot as plt
import numpy as np

raw = lum.data.Al_transition_radiation()
fig, ax = plt.subplots()
ax.plot(raw.axes_manager.signal_axes[0].axis, raw.data, label="Al measurement")
ax.axhline(300, color="0.35", linestyle="--", label="Estimated dark level")
ax.set(xlabel="Wavelength (nm)", ylabel="Detector counts per channel")
ax.legend()

# %%
# Compare the assumed dark level with a constant fitted over 128–134 nm.
# This window averages about 435 counts and may include other signal. The
# offset choice matters most where the calibration spectrum is weak.
offset_model = raw.remove_background(background_type="Offset", signal_range=(128., 134.))
hs.plot.plot_spectra(
    [raw - 300.0, offset_model], style="overlap",
    legend=["Subtract 300 counts", "Subtract fitted offset"],
)

# %%
# Use the nominal offset for the calibration. Dividing by the local channel
# width converts counts per channel to counts per nm.
al = raw.isig[200.0:800.0]
wavelength = al.axes_manager.signal_axes[0]
tr_spec = (al - 300.0) / np.gradient(wavelength.axis)
tr_spec.metadata.General.title = "Dark-subtracted Al spectrum"
tr_spec.metadata.Signal.quantity = "Intensity (counts/nm)"
tr_spec.plot()

# %%
# Calculate the Al photon yield following Brenny et al. [Brenny]_ with
# :func:`~lumispy.utils.transition_radiation_nm` and McPeak's optical constants.
# The backward hemisphere approximates the collection geometry. Higher beam
# current and acceleration voltage can improve the signal-to-noise ratio;
# use the measured beam energy in the calculation.
ref = lum.utils.transition_radiation_nm(
    electron_energy=20,
    material_dataset="Al_mcpeak",
    angular_axis=(0, 90, 181),
    spectral_axis=wavelength,
)
ref.set_signal_type("Luminescence")
ref.metadata.General.title = "Theoretical transition radiation from Al"
ref.metadata.Signal.quantity = "Photon yield (photons per electron per nm)"
ref.plot()

# %%
# Divide the theoretical yield by the measured Al spectrum using
# :meth:`~lumispy.signals.common_luminescence.CommonLumi.calculate_spectral_response`.
# Normalize at 450 nm to obtain a relative correction.
corr = tr_spec.calculate_spectral_response(ref)
corr /= corr.isig[450.0].data.item()
corr.metadata.General.title = "Relative spectral correction"
corr.metadata.Signal.quantity = "Correction factor"
corr.plot()

# %%
# Subtract the measured AlN dark spectrum as in
# :ref:`sphx_glr_auto_examples_data_processing_remove_measured_background.py`.
# Apply :meth:`~lumispy.signals.common_luminescence.CommonLumi.spectral_response_correction`
# within the calibrated range, including the 208 and 400 nm emission bands.
sample = lum.data.AlN_spectrum().mean().remove_background(
    signal_range="full", background_type="Scalable fixed pattern",
    background_signal=lum.data.AlN_background(), yscale=False,
)
sample = sample.isig[201.0:799.0]
# Converting to counts per nm changes the AlN 208-to-400 nm intensity
# ratio by less than 0.01%.
sample = sample / np.gradient(sample.axes_manager.signal_axes[0].axis)
sample.metadata.Signal.quantity = "Intensity (counts/nm)"
corrected = sample.spectral_response_correction(corr)
# Show both emission bands on one scale, then enlarge the band near 400 nm.
fig, (overview, detail) = plt.subplots(2, 1, figsize=(7, 6))
for spectrum, label in [(sample, "Dark-subtracted AlN"), (corrected, "Corrected AlN")]:
    axis = spectrum.axes_manager.signal_axes[0].axis
    overview.plot(axis, spectrum.data, label=label)
    band = (axis >= 350) & (axis <= 450)
    detail.plot(axis[band], spectrum.data[band])
overview.set(ylabel="Intensity (counts/nm)")
overview.legend()
detail.set(xlabel="Wavelength (nm)", ylabel="Intensity (counts/nm)")
fig.tight_layout()

# sphinx_gallery_start_ignore
# sphinx_gallery_thumbnail_number = 6
# sphinx_gallery_end_ignore
