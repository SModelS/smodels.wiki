#acl +DeveloperGroup:read,write -All:write,read Default

= Jory Sonneveld =

http://phys.onmybike.nl

== TODO list for the likelihoods effort ==
 * document our mathematical procedure with latex
 * use python-scipy to solve numerically for &mu;,,max,,
 * compute the &chi;^2^ variable 
 * compute the likelihood (Eq 3.21)
 * closure test: start from a 95% CL upper limit on the xsec, compute chi2, compute L, compute the 95% CL upper limit again. Compare. Assume that observed == expected.
 * simulate experiments, draws nb, ns, nobs from Poissonian distributions. Produce "fake" experimental results, i.e. compute the 95% CL upper limits (observed and expected), put that into our machinery, compute the &mu;,,max,,, compute the &chi;^2^, compute the &chi;^2^ probability. 
 * migrate to smodels-develop (from smodels-master)
 * get gealistic values for s,b,nobs from the database
 * merge the git "likelihoods" branch [1] with develop or main, together with WW and AL
 * try combinations of likelihoods
 * create likelihood objects for the "Bayesian priors" given in the fittino paper (Table 2 in arXiv:1204.4199) 
 * apply SModelS with likelihoods to the cMSSM, discuss the result in great detail (maybe together with the Vienna PhD student?)
 * apply SModelS to a model other than the cMSSM (maybe the LFT model?)
 * ideally, if the experiments also published the "+-1 sigma_experiment" upper limits, we could also take into account the nuisances. Unfortunately they dont.

== Done ==
