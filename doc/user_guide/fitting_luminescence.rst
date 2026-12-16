.. _fitting_luminescence:

Fitting luminescence data
*************************

LumiSpy is compatible with :external+hyperspy:ref:`HyperSpy model fitting 
<model-label>`.
It can fit using both :external+hyperspy:ref:`uniform and and non-uniform axes
<Axes_types>` 
(e.g. energy scale). A general introduction can be found in the
:external+hyperspy:ref:`HyperSpy user guide <model-label>`.

A detailed example is given in the ``Fitting_tutorial`` in the 
`HyperSpy demos repository <https://github.com/hyperspy/hyperspy-demos>`_.
See also the `LumiSpy demo notebooks <https://github.com/LumiSpy/lumispy-demos>`_
for examples of data fitting.

.. Note::
    The :ref:`jacobian` may affect the shape, in particular of broader peaks.
    It is therefore highly recommended to convert luminescence spectra from
    wavelength to the :ref:`energy axis <energy_axis>` prior to any fitting
    to obtain the true emission energy.
    See e.g. [Wang]_ and [Mooney]_.

TODO: Show how to extract the *modeled signal* with all/one component.



.. _fitting_transients:

Fitting luminescence transients
===============================

The :class:`~lumispy.components.ConvGaussExp` component describes an
exponential decay convolved with a Gaussian instrument response function
(IRF). The parameters ``tau`` and ``sigma`` describe the decay time and
Gaussian width, respectively. Both are expressed in the units of the time axis.

Both components can be appended to a HyperSpy model. In
:class:`~lumispy.components.ConvGaussTwoExp`, two decay terms have separate
heights and lifetimes, but share the onset ``t0`` and Gaussian width
``sigma``. The Gaussian FWHM describes the response width, whereas the
exponential time constants describe the decays.

See :ref:`sphx_glr_auto_examples_model_fitting_transient_model_fitting.py` for a
single-exponential fit to a mean transient and
:ref:`sphx_glr_auto_examples_model_fitting_gaassb_streak.py` for a
two-exponential fit to a wavelength-integrated streak image.

.. _fitting_variance:

Signal variance (noise)
=======================

TODO: Documentation on variance handling in the context of fitting,
in particular using :external:meth:`~hyperspy.api.signals.BaseSignal.estimate_poissonian_noise_variance`
 
For a detailed discussion, see [Tappy]_
