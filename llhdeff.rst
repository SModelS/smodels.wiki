See [[likelihoods]] for the computation of \chi^2 from upper limits.

== Likelihoods ==
Two methods can be used to calculate likelihoods:

 1. From upper limits
 1. From efficiencies

Both are intended for use to compute \chi^2 and which can then be used in fits of (SUSY) models to show regions of interest.

Whereever results (upper limits or efficiencies) are not covering a part of the parameter space of a certain model, the chi2 drops and also shows a 'region of interest'.

The first method can also be used for the second by using upper limits (observed and expected) computed from efficiencies.

Important note: A chi2 is conservative when it excludes more, which means it finds less. This is the opposite for limits, where one generally does not want to exclude too much: with a chi2, one does not want to 'find' too many interesting regions.


=== Likelihoods from efficiencies ===
Shown below are the likelihood computed using
  1. a method using scipy numeric integration which is now used in SModelS;
     this method is based on a previous method that used toys instead;
     it is called blike in the plots below.
  1. a method used in CheckMATE using toys;
  1. a method using scipy numeric integration (simple poisson*gauss)
     Note that this one is not yet properly normalized like the first integration
     method above
  1. a method using upper limits computed with SModelS
For each of these the chi2 is also computed using -2*log(likelihood/max(likelihood_s)) where the likelihood in the numerator is maximized over the number of signal events (nsig = nobs-nb).
A chi2 using an alternative method with ROOT in CheckMATE is also shown.
NB these plots are also in /home/jory/validation_plots on the smodels server.

{{http://www.desy.de/~sonnevej/llhd/600.0_100.0_llhd.png||width="500"}}
{{http://www.desy.de/~sonnevej/llhd/600.0_100.0_chi2.png||width="500"}}

{{http://www.desy.de/~sonnevej/llhd/600.0_400.0_llhd.png||width="500"}}
{{http://www.desy.de/~sonnevej/llhd/600.0_400.0_chi2.png||width="500"}}

{{http://www.desy.de/~sonnevej/llhd/1000.0_100.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/1000.0_100.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/1000.0_200.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/1000.0_200.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/1000.0_300.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/1000.0_300.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/1000.0_400.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/1000.0_400.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/1000.0_500.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/1000.0_500.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/1000.0_600.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/1000.0_600.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/1000.0_700.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/1000.0_700.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/1000.0_800.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/1000.0_800.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/1000.0_900.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/1000.0_900.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/1100.0_1000.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/1100.0_1000.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/1100.0_100.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/1100.0_100.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/1100.0_200.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/1100.0_200.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/1100.0_300.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/1100.0_300.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/1100.0_400.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/1100.0_400.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/1100.0_500.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/1100.0_500.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/1100.0_600.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/1100.0_600.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/1100.0_700.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/1100.0_700.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/1100.0_800.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/1100.0_800.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/1100.0_900.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/1100.0_900.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/500.0_200.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/500.0_200.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/500.0_300.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/500.0_300.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/500.0_400.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/500.0_400.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/600.0_100.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/600.0_100.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/600.0_200.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/600.0_200.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/600.0_300.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/600.0_300.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/600.0_400.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/600.0_400.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/600.0_500.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/600.0_500.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/700.0_100.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/700.0_100.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/700.0_200.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/700.0_200.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/700.0_300.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/700.0_300.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/700.0_400.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/700.0_400.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/700.0_500.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/700.0_500.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/700.0_600.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/700.0_600.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/800.0_100.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/800.0_100.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/800.0_200.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/800.0_200.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/800.0_300.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/800.0_300.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/800.0_400.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/800.0_400.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/800.0_500.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/800.0_500.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/800.0_600.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/800.0_600.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/800.0_700.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/800.0_700.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/900.0_100.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/900.0_100.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/900.0_200.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/900.0_200.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/900.0_300.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/900.0_300.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/900.0_400.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/900.0_400.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/900.0_500.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/900.0_500.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/900.0_600.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/900.0_600.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/900.0_700.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/900.0_700.0_llhd.png||width='500'}}

{{http://www.desy.de/~sonnevej/llhd/900.0_800.0_chi2.png||width='500'}}
{{http://www.desy.de/~sonnevej/llhd/900.0_800.0_llhd.png||width='500'}}







=== Likelihoods from efficiencies, spring 2016 ===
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

{{attachment:t1_cls_validation_eff_few05ATLAS-CONF-2013-054.png||width="900"}}

{{attachment:t1_cls_validation_eff_few05CMS-SUS-13-012.png||width="900"}}


=== [Work from 2014] Likelihoods from efficiencies ===

With the above method for likelihoods from upper limits one could obtain Gaussian likelihoods and \chi^2 indirectly from efficiencies using the observed and expected upper limits that are computed from efficiencies.

One can also directly compute likelihoods from efficiencies.
Mathematical procedure for likelihoods from efficiencies: [[http://phys.onmybike.nl/likelihood_notes.pdf|meeting Vienna 2014-12-10]]

Seems to give close upper limits for MHT analysis; however need more tests and other way to calculate upper limit from chi2 (chi2 is based on CLs+b instead of CLs).
{{attachment:chi2_efficiencies.png||width="900"}}

See also a more elaborate description in  [[http://phys.onmybike.nl/sonneveld_thesis_RWTHAachen.pdf|my phd thesis]].
