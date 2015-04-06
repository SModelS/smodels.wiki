See also [[jory|ToDoList]] for likelihoods effort

== Likelihoods ==
Currently two methods are being implemented to calculate likelihoods:

 1. From upper limits
 1. From efficiencies

Both are intended for use to compute \chi^2 and which can then be used in fits. The first method seems not to yield satisfactory results. It misses parts of parameter space in exclusions which could lead to preferred fit regions that should not be there.

The second method needs efficiency maps (it is currently tested with CMS efficiencies from own database).

=== Likelihoods from upper limits ===
Mathematical procedure for likelihoods [[http://phys.onmybike.nl/likelihoods_ul.pdf|from upper limits]]

Based on [[http://arxiv.org/abs/1202.3415|arxiv:1202.3415]]

Not satisfactory because of weak exclusions in comparison with e.g. Atlas for e.g. cMSSM (with expected=observed upper limit): {{attachment:chi2_upperlimits.png||width="900"}}

=== Likelihoods from efficiencies ===
Mathematical procedure for likelihoods from efficiencies: [[http://phys.onmybike.nl/likelihood_notes.pdf|meeting Vienna 2014-12-10]]

Seems to give close upper limits for MHT analysis; however need more tests and other way to calculate upper limit from chi2 (chi2 is based on CLs+b instead of CLs).
{{attachment:chi2_efficiencies.png||width="900"}}

See also more [[http://poisson:gauss@phys.onmybike.nl/fits/gaussian_approx.pdf|extensive draft]] on likelihoods.
