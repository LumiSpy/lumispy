"""
Remove a measured dark background
=================================

Subtract a measured dark spectrum from the spatially averaged AlN emission with the
:external:meth:`~hyperspy.api.signals.Signal1D.remove_background` method
and the ``Scalable fixed pattern`` background model (HyperSpy >= 2.5).
"""

# %%
# Load the experimental AlN spectrum image and the measured dark background
# (single spectrum).
import lumispy as lum

spec = lum.data.AlN_spectrum().mean()
bkg = lum.data.AlN_background()

# %%
# Plot the mean spectrum to keep the comparison in one dimension. The same
# subtraction can be applied at every position of the original spectrum image.
spec.plot()

# %%
# The measured dark spectrum includes the detector offset of about
# 300 counts per channel for this acquisition.
bkg.plot()

# %%
# Subtract the measured dark spectrum across the full wavelength range.
# The default, ``yscale=False``, keeps the measured background amplitude.
corr = spec.remove_background(
    signal_range="full",
    background_type="Scalable fixed pattern",
    background_signal=bkg,
    yscale=False,
)
corr.plot()

# sphinx_gallery_start_ignore
# sphinx_gallery_thumbnail_number = 2
# sphinx_gallery_end_ignore
