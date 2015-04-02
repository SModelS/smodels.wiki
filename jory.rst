#acl +DeveloperGroup:read,write -All:write,read Default
= Jory Sonneveld =
http://phys.onmybike.nl

== TODO list for the likelihoods effort ==
 * likelihood from efficiencies: write unittests for chi2
 * try combinations of likelihoods for efficiency method
 * test likelihoods with efficiencies from smodels-develop
 * migrate to smodels-develop (from smodels-master)
 * get gealistic values for s,b,nobs from the database
 * merge the git "likelihoods" branch [1] with develop or main, together with WW and AL
 * create likelihood objects for the "Bayesian priors" given in the fittino paper (Table 2 in arXiv:1204.4199)
 * apply SModelS with likelihoods to the cMSSM, discuss the result in great detail: currently collaborating with Fittino members in Bonn on this
 * apply SModelS to a model other than the cMSSM (maybe the LFT model?)
 * ideally, if the experiments also published the "+-1 sigma_experiment" upper limits, we could also take into account the nuisances. Unfortunately they dont.

== Done ==
 * document our mathematical procedure with latex: [[http://phys.onmybike.nl/likelihoods_ul.pdf|from upper limits]], from efficiencies: [[http://phys.onmybike.nl/likelihood_notes.pdf|meeting Vienna 2014-12-10]]
 * closure test: start from a 95% CL upper limit on the xsec, compute chi2,  compute L, compute the 95% CL upper limit again. Compare. Assume that  observed == expected. Implementation: chi2 function will not return the mean of the Gaussian approximation for the chi2 unless closure holds.
 * tried combinations of likelihoods for upper limit method. still missing areas in exclusion (weak exclusions).
 * compute the χ^2^ variable: unit tests and a recipe exist for this
 * compute the likelihood (Eq 3.21) for upper limit method
 * For upper limit method: simulate experiments, draws nb, ns, nobs from Poissonian distributions.  Produce "fake" experimental results, i.e. compute the 95% CL upper  limits (observed and expected), put that into our machinery, compute the  μ,,max,,, compute the χ^2^, compute the χ^2^ probability (see #acl +DeveloperGroup:read,write -All:write,read Default Jory Sonneveld http://phys.onmybike.nl <<BR>>TODO list for the likelihoods effort
 * likelihood from efficiencies: write unittests for chi2
 * try combinations of likelihoods for efficiency method
 * test likelihoods with efficiencies from smodels-develop
 * migrate to smodels-develop (from smodels-master)
 * get gealistic values for s,b,nobs from the database
 * merge the git "likelihoods" branch [1] with develop or main, together with WW and AL
 * create likelihood objects for the "Bayesian priors" given in the fittino paper (Table 2 in arXiv:1204.4199)
 * apply SModelS with likelihoods to the cMSSM, discuss the result in great detail: currently collaborating with Fittino members in Bonn on this
 * apply SModelS to a model other than the cMSSM (maybe the LFT model?)
 * ideally,  if the experiments also published the "+-1 sigma_experiment" upper  limits, we could also take into account the nuisances. Unfortunately  they dont.
 *

== Done ==
 * document our mathematical procedure with latex: [[http://phys.onmybike.nl/likelihoods_ul.pdf|from upper limits]], from efficiencies: [[http://phys.onmybike.nl/likelihood_notes.pdf|meeting Vienna 2014-12-10]]
 * closure test: start from a 95% CL upper limit on the xsec, compute chi2,  compute L, compute the 95% CL upper limit again. Compare. Assume that  observed == expected. Implementation: chi2 function will not return the mean of the Gaussian approximation for the chi2 unless closure holds.
 * tried combinations of likelihoods for upper limit method. still missing areas in exclusion (weak exclusions).
 * compute the χ^2^ variable: unit tests and a recipe exist for this
 * compute the likelihood (Eq 3.21) for upper limit method
 * For upper limit method: simulate experiments, draws nb, ns, nobs from Poissonian distributions.  Produce "fake" experimental results, i.e. compute the 95% CL upper  limits (observed and expected), put that into our machinery, compute the  μ,,max,,, compute the χ^2^, compute the χ^2^ probability (see
 #acl +DeveloperGroup:read,write -All:write,read Default Jory Sonneveld
 http://phys.onmybike.nl
 <<BR>>TODO list for the likelihoods effort
 * likelihood from efficiencies: write unittests for chi2
 * try combinations of likelihoods for efficiency method
 * test likelihoods with efficiencies from smodels-develop
 * migrate to smodels-develop (from smodels-master)
 * get gealistic values for s,b,nobs from the database
 * merge the git "likelihoods" branch [1] with develop or main, together with WW and AL
 * create likelihood objects for the "Bayesian priors" given in the fittino paper (Table 2 in arXiv:1204.4199)
 * apply SModelS with likelihoods to the cMSSM, discuss the result in great detail: currently collaborating with Fittino members in Bonn on this
 * apply SModelS to a model other than the cMSSM (maybe the LFT model?)
 * ideally,  if the experiments also published the "+-1 sigma_experiment" upper  limits, we could also take into account the nuisances. Unfortunately  they dont.

== Done ==
 * document our mathematical procedure with latex: [[http://phys.onmybike.nl/likelihoods_ul.pdf|from upper limits]], from efficiencies: [[http://phys.onmybike.nl/likelihood_notes.pdf|meeting Vienna 2014-12-10]]
 * closure test: start from a 95% CL upper limit on the xsec, compute chi2,  compute L, compute the 95% CL upper limit again. Compare. Assume that  observed == expected.
 Implementation: chi2 function will not return the mean of the Gaussian approximation for the chi2 unless closure holds.
 * tried combinations of likelihoods for upper limit method. still missing areas in exclusion (weak exclusions).
 * compute the χ^2^ variable: unit tests and a recipe exist for this
 * compute the likelihood (Eq 3.21) for upper limit method
 * For upper limit method: simulate experiments, draws nb, ns, nobs from Poissonian distributions.  Produce "fake" experimental results, i.e. compute the 95% CL upper  limits (observed and expected), put that into our machinery, compute the  μ,,max,,, compute the χ^2^, compute the χ^2^ probability (see [[http://poisson:gauss@phys.onmybike.nl/fits/gaussian_approx.pdf|extensive document]] )

 * )
 *
