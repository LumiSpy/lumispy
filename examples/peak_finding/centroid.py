"""
Centroid (center of mass)
=========================

This example uses :meth:`~lumispy.signals.luminescence_spectrum.LumiSpectrum.centroid`
to determine the intensity-weighted mean position of a luminescence peak.
The centroid can be useful for asymmetric peaks.
"""

# %%
import lumispy as lum

# Load the InGaN spectrum image.
s = lum.data.ingan_hyperspectral_map()
s.plot()

# %%
# Remove the constant background and isolate the short-wavelength band.
corrected = s.remove_background(signal_range=(348.0, 360.0), background_type="Offset")
centroid = corrected.centroid(signal_range=(370.0, 440.0))
centroid.plot(cmap="viridis")

# sphinx_gallery_start_ignore
# sphinx_gallery_thumbnail_number = 2
# sphinx_gallery_end_ignore
