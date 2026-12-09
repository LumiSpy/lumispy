"""
Fit two exponential decays to a streak image
============================================

Fit the wavelength-integrated emission of a Ga(As,Sb) nanowire with
two exponential decays convolved with a common Gaussian instrument response.
"""

# %%
import hyperspy.api as hs

import lumispy as lum
from lumispy.components import ConvGaussTwoExp

streak = lum.data.gaassb_streak_image()
streak.plot()

# %%
# Use wavelength as the navigation axis. Each wavelength now selects a
# time trace. Compare three detector channels across the emission band.
traces = streak.spec2nav()
wavelengths = (870.0, 880.0, 890.0)
ax = hs.plot.plot_spectra(
    [traces.inav[wavelength] for wavelength in wavelengths],
    style="overlap",
    legend=[f"{wavelength:.0f} nm" for wavelength in wavelengths],
)
ax.set_title("Emission at selected wavelengths")

# %%
# Integrate all wavelength channels at each time delay. Divide the resulting
# trace by its maximum so that the peak intensity is one.
total = traces.integrate1D(axis=traces.axes_manager.navigation_axes[0])
total = total / total.data.max()
total.metadata.General.title = "Wavelength-integrated emission"
total.metadata.Signal.quantity = "Normalized intensity"
total.plot()

# %%
# Fit both amplitudes and decay times with a shared onset and response width.
# The weak, slow contribution changes little over the recorded time window,
# so its lifetime is poorly constrained.
model = total.create_model()
decays = ConvGaussTwoExp(height1=1.2, height2=0.05, t0=20, sigma=10, tau1=55, tau2=180)
decays.t0.bmin, decays.t0.bmax = -10, 60
decays.sigma.bmin, decays.sigma.bmax = 1, 30
model.append(decays)
model.fit(bounded=True)

# The blue curve shows the fitted model. The green curve shows the residual
# (measurement minus fit) on the same normalized intensity scale.
model.plot(plot_residual=True)

# sphinx_gallery_start_ignore
# sphinx_gallery_thumbnail_number = 4
# sphinx_gallery_end_ignore
