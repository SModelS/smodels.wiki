#acl +DeveloperGroup:read,write,revert -All:write,read Default
<<LockedPage()>>
See also [[jory|ToDoList]] for likelihoods effort.

For likelihoods from efficiencies, see [[llhdeff]].


For older results see also [[chi2morevalidation]], [[chi2altratios]] (earlier suggested studies) and [[chi2expVSobs]] (possible explanation for the 'islands') for further studies of the validation in SModelS develop branch (spring 2016) shown below.


This module is intended for use to compute \chi^2 and which can then be used in fits of (SUSY) models to show regions of interest.

Whereever results (upper limits or efficiencies) are not covering a part of the parameter space of a certain model, the \chi^2 drops and also shows a 'region of interest'.

See also {{attachment:llhd.pdf}}

Attached are recipes for
  * Computing a chi2 from upper limits in the database: [[attachment:recipe_chi2_upperlimit.ipynb]]
  * Computing a chi2 from upper limits from efficiency map results in the database: [[attachment:recipe_chi2_efficiencymap_upperlimits.ipynb]]
  * Drawing the likelihood used for computing a chi2 and obtaining UL back from the likelihood: [[attachment:method_chi2_from_upper_limits.ipynb]]
    The latter is always used as a check -- when the UL cannot be obtained back from the likelihood no chi2 will be given.

=== Likelihoods from upper limits ===
A Gaussian likelihood is computed from an observed and an expected upper limit.
The procedure is described in section 6.2 in [[http://phys.onmybike.nl/sonneveld_thesis_RWTHAachen.pdf|my phd thesis.]]
This procedure is based on the one described in [[http://arxiv.org/abs/1202.3415|arxiv:1202.3415]].

The program is implemented in smodels/tools/likelihoods.py , where a mean and standard deviation for the Gaussian likelihood are computed from observed and expected upper limits.
As a check, only when the upper limits can be recomputed from this mean and standard deviation a result (likelihood or \chi^2) is given. This is built into the program.
There are also several unit tests written for this program.

To show closure, the CMS analysis SUS-13012 was used which had provided both observed and expected upper limits: the contour from \chi^2 = 2.71 (corresponding to one degree of freedom and a one-sided 95% C.L.) is compared to the original limit contour from CMS.

In this figure \chi^2 are shown for the T2 (squark production, with the squark decaying to a quark and LSP) simplified model.
from CMS is shown (blue), which coincides with
  1. The contour obtained from SModelS results where theory/observed upper limit = 1 (red);
  1. The contour through \chi^2 = 2.71 corresponding to one degree of freedom and a one-sided 95% C.L. (orange, dashed);
  1. The confidence level computed from \chi^2 = 0.95 (pink, dotted).
The expected exclusion contour from CMS is also shown (blue, dashed).
In case no expected limits are present, it is assumed that the expected limit is equal to the observed upper limit. The contour through \chi^2 = 2.71 where a \chi^2 was computed using observed upper limits only is also shown (green, dashed line).
{{attachment:chi2_cls.png | width=900}}

The heat map below shows results with the \chi^2 computed using observed upper limits only:
{{attachment:mht_t2_chi2_obs_only.png| width=900}}

See also [[http://phys.onmybike.nl/sonneveld_thesis_RWTHAachen.pdf|my phd thesis]].



=== Validation in SModelS develop branch (February 2016) ===
Below are validations for the T1 simplified model in the developing version of SModelS for four analyses with efficiency results.
(See also [[chi2morevalidation]] for further studies.)
Note that the purple and red solid lines should coincide if the \chi^2 is to give the same limit as the ratio ('R'-value) from SModelS.
The blue dashed line (using expected limits from SModelS) and the magenta dashed line (a \chi^2 computed with only observed upper limits showing the error when no expected limits are available) are not expected to agree.
{{attachment:t1_chi2_validation_eff_ATLAS-CONF-2013-054.png|width=600}}
{{attachment:t1_chi2_validation_eff_ATLAS-CONF-2013-047.png|width=600}}
{{attachment:t1_chi2_validation_eff_ATLAS-SUSY-2013-02.png|width=600}}
{{attachment:t1_chi2_validation_eff_CMS-SUS-13-012.png|width=600}}

Below are validations for the T1 simplified model in the developing version of SModelS using the result with the largest ratio (theory/observed upper limit) for efficiency results (top), efficiency and upper limit results (middle), and upper limit results only (bottom).
{{attachment:t1_chi2_validation.png| width=600}}
{{attachment:t1_chi2_validation_ul_and_eff.png| width=600}}
{{attachment:t1_chi2_validation_ul.png| width=600}}
