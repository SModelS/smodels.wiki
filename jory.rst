#acl +DeveloperGroup:read,write -All:write,read Default
= Jory Sonneveld =
http://phys.onmybike.nl

Working on [[http://smodels.hephy.at/wiki/likelihoods|likelihoods]]

Also working on: a [[http://smodels.hephy.at/wiki/pid_patch|missing topology PIDs SModelS v1.0.3 extension]]


== TODO list ==
=== Current ===
 * XML printer:
      * no nonstandard dependencies (see e.g. MadAnalysis)
      * XML, JSON, python dictionary (units and unitless) output (separate module);
      * Decide what to put into python dictionary;
      * Test in develop;
      * Provide ipython notebook.
 * Missing topologies: way of displaying missing simplified models (definition?);
 * Most problematic/slowest points as seen by Fittino?
 * Likelihoods:
      * Show statistical and systematic errors with it (in database, see which dominates);
 * Advertise SModelS within CMS (with Wolfgang) and ATLAS (with Suchita and others);
 * How to use 1sigma bands on upper limits in likelihoods;
 * Loading SModelS database in other codes:
      * from C++: externally loading database with pointer;
      * keep python session opened in C++;

=== More ideas ===
 * incorporate errors from luminosity, upper limits, theory cross section
 * try combinations of likelihoods for efficiency method
 * likelihood from efficiencies: write unittests for chi2
 * create likelihood objects for the "Bayesian priors" given in the fittino paper (Table 2 in arXiv:1204.4199)
 * apply SModelS to a model other than the cMSSM (maybe the LFT model?)
 * ideally, if the experiments also published the "+-1 sigma_experiment" upper limits, we could also take into account the nuisances. Unfortunately they don't.
 * Likelihoods:
     * Maps with standard deviation from nobs not nb;
     * Discuss with someone from experiment (like Philip Bechtle)
              * the method for computing chi2 from upper limits;
              * the treatment of systematics in chi2 from UL and efficiencies (Normal? LogNormal?)

== Done ==
 * Likelihoods:
      * Chi2 validation using observed and expected UL results in database;
      * Implement likelihoods directly from efficiency maps;
      * Compare chi2 and likelihoods from both methods;
      * Chi2 validation using observed and expected UL results in database;
      * Implement likelihoods directly from efficiency maps;
      * Compare chi2 and likelihoods from both methods;
 * Documentation on likelihoods in twiki;
 * Looking into 'islands' produced with chi2 method
   Showed difference expected and observed upper limits: [[chi2obsVSexp]]
 * Published 13 TeV results SUS-15-002 online;
 * make a few validation plots for likelihoods from upper limits in smodels-develop:
    * Get chi2, upper limit results for T1 and T2 over a range of masses in steps of 20 GeV
    * Show a heat map of the chi2 and contours for 
      1. the SModelS simplified model exclusion
      1. a value of chi2 corresponding to 95% CL see below and [[chi2morevalidation]]
 * convert validation into unit test [[in develop]]
 * prepare a patch for public version of SModelS -- deprecated (in develop now)
 * merge the git "likelihoods" branch with or add the module and unit test to develop or master
 * document our mathematical procedure with latex: [[http://phys.onmybike.nl/likelihoods_ul.pdf|from upper limits]], from efficiencies: [[http://phys.onmybike.nl/likelihood_notes.pdf|meeting Vienna 2014-12-10]]
 * closure test: start from a 95% CL upper limit on the xsec, compute chi2,  compute L, compute the 95% CL upper limit again. Compare. Assume that  observed == expected. Implementation: chi2 function will not return the mean of the Gaussian approximation for the chi2 unless closure holds.
 * tried combinations of likelihoods for upper limit method. still missing areas in exclusion (weak exclusions).
 * compute the χ^2^ variable: unit tests and a recipe exist for this
 * compute the likelihood (Eq 3.21) for upper limit method
 * For upper limit method: simulate experiments, draws nb, ns, nobs from Poissonian distributions.  Produce "fake" experimental results, i.e. compute the 95% CL upper  limits (observed and expected), put that into our machinery, compute the  μ,,max,,, compute the χ^2^, compute the χ^2^ probability (see [[http://phys.onmybike.nl/sonneveld_thesis_RWTHAachen.pdf|extensive document]] )
 * get gealistic values for s,b,nobs from the database
 * apply SModelS with likelihoods to the cMSSM, discuss the result in great detail
