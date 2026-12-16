"""
Identify emission peaks in a spectrum
=====================================

Locate two emission bands in a single InGaN spectrum using
:external:meth:`~hyperspy.api.signals.Signal1D.find_peaks1D_ohaver`.
The selected wavelength range contains both peaks.
"""

# %%
import hyperspy.api as hs
import lumispy as lum

spec = lum.data.ingan_hyperspectral_map().inav[0, 0].isig[375.0:490.0]

# %%
# Ignore features below 20% of the strongest band and estimate each peak
# position from the seven channels around its maximum. Plot the spectrum
# with marked peak positions.
peaks = spec.find_peaks1D_ohaver(
    amp_thresh=0.2 * spec.data.max(), slope_thresh=3, peakgroup=7
)[0]
spec.plot()
spec.add_marker(
    hs.plot.markers.VerticalLines(offsets=peaks["position"], colors="tab:blue", linestyles="--")
)

# %%
# Finally, output the peak characteristics.
print("Peak positions:", peaks["position"])
print("Peak intensities:", peaks["height"])
print("Peak widths:", peaks["width"])
