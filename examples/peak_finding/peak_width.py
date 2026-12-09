"""
Peak width (FWHM) after background subtraction
==============================================

This example uses :external:meth:`~hyperspy.api.signals.Signal1D.estimate_peak_width`
to estimate the full width at half maximum (FWHM) of a luminescence peak
after subtracting a constant background.
"""

# %%
import lumispy as lum

# Load the InGaN spectrum image and plot the spectra.
s = lum.data.ingan_hyperspectral_map()
s.plot()

# %%
# Estimate a constant background in the 348–360 nm range and subtract it
# without interactive parameter selection.
corrected = s.remove_background(signal_range=(348.0, 360.0), background_type="Offset")

# Limit the analysis to the short-wavelength band. A width is undefined where the
# spectrum has more or fewer than two half-maximum crossings.
peak = corrected.isig[370.0:440.0]
width = peak.estimate_peak_width()
width.metadata.Signal.quantity = "Peak width (nm)"

# %%
# Plot the estimated peak width.
width.plot(cmap="viridis")

# sphinx_gallery_start_ignore
# sphinx_gallery_thumbnail_number = 3
# sphinx_gallery_end_ignore
