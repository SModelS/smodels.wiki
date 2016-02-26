See also [[jory|ToDoList]] for likelihoods effort.

For likelihoods from efficiencies, see [[llhdeff]].

== Likelihoods ==
Currently two methods are being implemented to calculate likelihoods:

 1. From upper limits
 1. From efficiencies

Both are intended for use to compute \chi^2 and which can then be used in fits of (SUSY) models to show regions of interest.

Whereever results (upper limits or efficiencies) are not covering a part of the parameter space of a certain model, the \chi^2 drops and also shows a 'region of interest'.

The first method has been fully developed, and can also be used for the second by using upper limits (observed and expected) computed from efficiencies.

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



=== Likelihoods from efficiencies ===

With the above method for likelihoods from upper limits one could obtain Gaussian likelihoods and \chi^2 indirectly from efficiencies using the observed and expected upper limits that are computed from efficiencies.

One can also directly compute likelihoods from efficiencies.
Mathematical procedure for likelihoods from efficiencies: [[http://phys.onmybike.nl/likelihood_notes.pdf|meeting Vienna 2014-12-10]]

Seems to give close upper limits for MHT analysis; however need more tests and other way to calculate upper limit from chi2 (chi2 is based on CLs+b instead of CLs).
{{attachment:chi2_efficiencies.png||width="900"}}

See also a more elaborate description in  [[http://phys.onmybike.nl/sonneveld_thesis_RWTHAachen.pdf|my phd thesis]].
