"""
Transient fitting
=================

This example fits a time-resolved InGaN luminescence signal using
:class:`~lumispy.components.ConvGaussExp`, an exponential decay convolved
with a Gaussian instrument response.
"""

# %%
import matplotlib.pyplot as plt

import lumispy as lum
from lumispy.components import ConvGaussExp

# Load the transient map and average the navigation positions.
s = lum.data.ingan_transient_map()

transient = s.mean()
transient.plot(norm="log")

# %%
# Estimate the onset, width and decay time from the mean transient (in ns).
model = transient.create_model()
decay = ConvGaussExp(height=450, t0=2.64, sigma=0.035, tau=0.10)
model.append(decay)

# %%
# Set sub-nanosecond bounds for this time axis, including a lower bound
# on tau below its default of 1.
decay.height.bmin = 0.0
decay.t0.bmin = 2.55
decay.t0.bmax = 2.75
decay.sigma.bmin = 0.005
decay.sigma.bmax = 0.15
decay.tau.bmin = 0.005
decay.tau.bmax = 0.5

# %%
# Fit the transient and plot the result.
model.fit(bounded=True)
# Compare the decay on a log intensity scale. Keep the signed residual linear.
time_axis = transient.axes_manager.signal_axes[0]
fit = model.as_signal().data
fig, (ax, residual_ax) = plt.subplots(2, 1, sharex=True)
ax.plot(time_axis.axis, transient.data, label="Measurement")
ax.plot(time_axis.axis, fit, label="Fit")
ax.set_yscale("log", nonpositive="mask")
ax.set_ylabel("Intensity (counts)")
ax.legend()
residual_ax.plot(time_axis.axis, transient.data - fit)
residual_ax.axhline(0, color="0.5", linestyle="--")
residual_ax.set(xlabel=f"Time ({time_axis.units})", ylabel="Residual")
fig.tight_layout()

# Systematic residuals show where a single exponential cannot describe
# the averaged transient. Treat the fitted lifetime as an approximation.



print(f"Decay time: {decay.tau.value:.3f} ns")
print(f"Gaussian FWHM: {decay.fwhm:.3f} ns")

# sphinx_gallery_start_ignore
# sphinx_gallery_thumbnail_number = 2
# sphinx_gallery_end_ignore
