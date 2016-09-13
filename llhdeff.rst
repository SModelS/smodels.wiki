See [[likelihoods]] for the computation of \chi^2 from upper limits.

== Likelihoods ==
Two methods can be used to calculate likelihoods:

 1. From upper limits
 1. From efficiencies

Both are intended for use to compute \chi^2 and which can then be used in fits of (SUSY) models to show regions of interest.

Whereever results (upper limits or efficiencies) are not covering a part of the parameter space of a certain model, the chi2 drops and also shows a 'region of interest'.

The first method has been fully developed, and can also be used for the second by using upper limits (observed and expected) computed from efficiencies.

Important note: A chi2 is conservative when it excludes more, which means it finds less. This is the opposite for limits, where one generally does not want to exclude too much: with a chi2, one does not want to 'find' too many interesting regions.


=== Likelihoods from efficiencies ===
Shown here are the chi2 as computed from CLs using the function from MA5 (blue) and the SModelS exclusion line (red dotted line). For comparison, the chi2 as computed from what was discussed with Rudi is also shown (green dotted line), as well as the chi2 from upper limits (magenta dotted line).
The CLs can also be obtained using the statistics module function _getPValue/_getPValue(s=0). 
A chi2 is then computed as on p2 of 
[[http://arxiv.org/abs/1102.4693 | arXiv:1102.4693]] (CLs+b) or p11 of 
[[http://arxiv.org/abs/0706.0652 | arXiv:0706.0652]] (CLs).

Here, the scipy.stats.(i)sf function is used to convert between CLs and Chi2.


See {{attachment:chi2cls.pdf||this document}} for more details.

{{attachment:t1_chi2cls_validation_eff_few2.71ATLAS-CONF-2013-047.png||width="900"}}

{{attachment:t1_chi2cls_validation_eff_few2.71ATLAS-SUSY-2013-02.png||width="900"}}

{{attachment:t1_chi2cls_validation_eff_few2.71ATLAS-CONF-2013-054.png||width="900"}}

{{attachment:t1_chi2cls_validation_eff_few2.71CMS-SUS-13-012.png||width="900"}}

{{attachment:t1_cls_validation_eff_few05ATLAS-CONF-2013-047.png||width="900"}}

{{attachment:t1_cls_validation_eff_few05ATLAS-SUSY-2013-02.png||width="900"}}

{{attachment:t1_clsb_validation_eff_few05ATLAS-CONF-2013-054.png||width="900"}}

{{attachment:t1_clsb_validation_eff_few05CMS-SUS-13-012.png||width="900"}}


=== [Work from 2014] Likelihoods from efficiencies ===

With the above method for likelihoods from upper limits one could obtain Gaussian likelihoods and \chi^2 indirectly from efficiencies using the observed and expected upper limits that are computed from efficiencies.

One can also directly compute likelihoods from efficiencies.
Mathematical procedure for likelihoods from efficiencies: [[http://phys.onmybike.nl/likelihood_notes.pdf|meeting Vienna 2014-12-10]]

Seems to give close upper limits for MHT analysis; however need more tests and other way to calculate upper limit from chi2 (chi2 is based on CLs+b instead of CLs).
{{attachment:chi2_efficiencies.png||width="900"}}

See also a more elaborate description in  [[http://phys.onmybike.nl/sonneveld_thesis_RWTHAachen.pdf|my phd thesis]].
