#format rst

Further validation of chi2 method in SModelS Develop branch
-----------------------------------------------------------

It was proposed to look into the 'islands' that showed up in exclusions derived from chi2 numbers: see likelihoods_.

It seems that this comes from a larger difference between the expected and observed upper limits: chi2obsVSexp_.

Two other studies were proposed:

1. plot only chi2 results where fluctations relative to the background were small and sufficient number of events (>10) existed;

#. change the value of drawing an exclusion line for theory/observed upper limit from 1 to a lower value to see if that coincides with the chi2 islands.

For lines through different ratios of theory/observed upper limit see chi2altratios_. For conservative plots (the first point above) see below.

Results for only small fluctuations and sufficient number of data events
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

See also `attachment:llhd.pdf`_llhd.pdf`attachment:None`_.

For estimating fluctuations compared to the background and the number of data events the computed mean and standard deviation (mean, std) used for the Gaussian approximation are used. Small fluctuations compared to background is defined as:

n_obs - b)/b <= 0.2

This can be rewritten as                                                                                                                             

1/((std**2*lumi/mean) -1) <= 0.2

because std = sqrt(nobs)/lumi and mean=nobs-b/lumi by construction.

A sufficient number of data events means

n_obs >= 10

which can be rewritten as

std**2 * lumi >= 10

because std = sqrt(nobs)/lumi by construction.

Note that the purple and red solid lines should coincide if the \chi^2 is to give the same limit as the ratio ('R'-value) from SModelS. The blue dashed line (using expected limits from SModelS) and the magenta dashed line (a \chi^2 computed with only observed upper limits showing the error when no expected limits are available) are not expected to agree. `attachment:t1_chi2_validation_eff_ratios_small_fluctATLAS-CONF-2013-054.png`_ `attachment:t1_chi2_validation_eff_ratios_small_fluctATLAS-CONF-2013-047.png`_ `attachment:t1_chi2_validation_eff_ratios_small_fluctATLAS-SUSY-2013-02.png`_ `attachment:t1_chi2_validation_eff_ratios_small_fluctCMS-SUS-13-012.png`_ `attachment:t1_chi2_validation_eff_ratios_large_nobsATLAS-CONF-2013-054.png`_ `attachment:t1_chi2_validation_eff_ratios_large_nobsATLAS-CONF-2013-047.png`_ `attachment:t1_chi2_validation_eff_ratios_large_nobsATLAS-SUSY-2013-02.png`_ `attachment:t1_chi2_validation_eff_ratios_large_nobsCMS-SUS-13-012.png`_ `attachment:t1_chi2_validation_eff_ratios_valid_gaussATLAS-CONF-2013-054.png`_ `attachment:t1_chi2_validation_eff_ratios_valid_gaussATLAS-CONF-2013-047.png`_ `attachment:t1_chi2_validation_eff_ratios_valid_gaussATLAS-SUSY-2013-02.png`_ `attachment:t1_chi2_validation_eff_ratios_valid_gaussCMS-SUS-13-012.png`_

.. ############################################################################

.. _likelihoods: ../likelihoods

.. _chi2obsVSexp: ../chi2obsVSexp

.. _chi2altratios: ../chi2altratios

