"""
Correct a luminescence spectrum using transition radiation
==========================================================

Use transition radiation (TR) from aluminium to estimate the relative
spectral sensitivity of a cathodoluminescence setup. The calibration and
sample spectra must be acquired with matching optical settings.
"""

# %%
# Start with the raw Al spectrum measured at 20 kV. The dashed line marks
# the estimated detector dark level of 300 counts per channel.
import hyperspy.api as hs
import lumispy as lum
import matplotlib.pyplot as plt
import numpy as np

raw = lum.data.aluminium_tr()
fig, ax = plt.subplots()
ax.plot(raw.axes_manager.signal_axes[0].axis, raw.data, label="Al measurement")
ax.axhline(300, color="0.35", linestyle="--", label="Estimated dark level")
ax.set(xlabel="Wavelength (nm)", ylabel="Detector counts per channel")
ax.legend()

# %%
# Select the working interval and subtract the dark level. The wavelength
# spacing varies across the detector, so divide by the local channel width
# to express the measurement per nm.
al = raw.isig[220.0:800.0]
wavelength = al.axes_manager.signal_axes[0]
measured = (al - 300.0) / np.gradient(wavelength.axis)
measured.metadata.General.title = "Dark-subtracted Al spectrum"
measured.metadata.Signal.quantity = "Intensity (counts/nm)"
measured.plot()

# %%
# Calculate the theoretical Al photon yield per nm using McPeak's optical
# constants. The backward hemisphere approximates the collection geometry.
reference = lum.utils.transition_radiation_nm(
    electron_energy=20,
    material_dataset="Al_mcpeak",
    angular_axis=(0, 90, 181),
    spectral_axis=wavelength,
)
reference.set_signal_type("Luminescence")
reference.metadata.General.title = "Theoretical transition radiation from Al"
reference.metadata.Signal.quantity = "Photon yield (photons per electron per nm)"
reference.plot()

# %%
# Divide the theoretical yield by the measured Al spectrum. Normalizing at
# 450 nm makes the curve a relative correction with a value of one there.
correction = reference.calculate_spectral_response(measured)
correction /= correction.isig[450.0].data.item()
correction.metadata.General.title = "Relative spectral correction"
correction.metadata.Signal.quantity = "Correction factor"
correction.plot()

# %%
# Subtract the AlN dark spectrum from the mean AlN measurement and convert
# to counts per nm. Multiply by the correction within the calibrated range.
sample = lum.data.AlN_Spectrum().mean() - lum.data.AlN_bkg()
sample = sample.isig[221.0:799.0]
sample = sample / np.gradient(sample.axes_manager.signal_axes[0].axis)
sample.metadata.Signal.quantity = "Intensity (counts/nm)"
corrected = sample.spectral_response_correction(correction)
hs.plot.plot_spectra(
    [sample, corrected],
    style="overlap",
    legend=["Dark-subtracted AlN", "Corrected AlN"],
)

# sphinx_gallery_thumbnail_number = 5
