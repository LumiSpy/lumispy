"""
Identify emission peaks in an InGaN spectrum
============================================

Locate two emission bands at one position in an InGaN spectrum image using
:external:meth:`~hyperspy.api.signals.Signal1D.find_peaks1D_ohaver`.
"""

# %%
import hyperspy.api as hs
import lumispy as lum

spectrum = lum.data.ingan_hyperspectral_map().inav[0, 0].isig[375.0:490.0]

# %%
# Ignore features below 20% of the strongest band and estimate each peak
# position from the seven channels around its maximum.
peaks = spectrum.find_peaks1D_ohaver(
    amp_thresh=0.2 * spectrum.data.max(), slope_thresh=3, peakgroup=7
)[0]
spectrum.plot()
spectrum.add_marker(
    hs.plot.markers.VerticalLines(offsets=peaks["position"], colors="tab:blue", linestyles="--")
)
print(peaks["position"])
