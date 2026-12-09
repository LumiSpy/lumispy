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

The following example fits an InGaN transient averaged over its navigation
positions. The starting values estimate the height, onset and width from
the measured trace. Bounds restrict the fit to plausible values on its ns
time axis:

.. code-block:: python

    import lumispy as lum
    from lumispy.components import ConvGaussExp

    s = lum.data.ingan_transient_map().mean()
    model = s.create_model()
    decay = ConvGaussExp(height=450, t0=2.64, sigma=0.035, tau=0.10)
    model.append(decay)
    decay.tau.bmin = 0.005
    decay.tau.bmax = 0.5
    model.fit(bounded=True)

The default lower bound of ``tau`` is 1, so it must be adjusted for the
sub-nanosecond decay in this dataset. See the :ref:`transient fitting example
<sphx_glr_auto_examples_model_fitting_transient_model_fitting.py>` for the
complete fit with bounds on the other parameters.

The :ref:`Ga(As,Sb) streak example
<sphx_glr_auto_examples_model_fitting_gaassb_streak.py>` integrates over wavelength and fits the resulting
transient with two exponential decays convolved with one Gaussian instrument
response. Both decay times are free parameters.


.. _fitting_variance:

Signal variance (noise)
=======================

TODO: Documentation on variance handling in the context of fitting,
in particular using :external:meth:`~hyperspy.api.signals.BaseSignal.estimate_poissonian_noise_variance`
 
For a detailed discussion, see [Tappy]_
