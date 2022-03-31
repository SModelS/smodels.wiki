
*The SModelS wiki can be found at* [https://smodels.github.io/](https://smodels.github.io/)

Todo for next SModelS version (2.2.x, x>0):

 * analysis combination when `experimentalFeatures = True`:
   - dataselector = upperLimit / efficiencyMap should choose type of results that enter the combination
   - otherwise, if dataselector = all, EM results should get precedence in the combination (i.e. when both, EMs and exp. ULs, are available for the same analysis)


Previous todo's

 * modelTester mode that returns all datasets -- done
 * validation mode that writes out next-to-best SRs -- done 
 * combination that runs with missing txname files
 * add new xsec computers -- still open

### Student Projects/Tasks

 * **MSSM EW-ino scan**

   * to what extent can we improve coverage [of mixed scenarios] by combining likelihoods from different analyses?

   * need EMs for all the leading EW searches --> recasting 

 * **IDM scenario** : add EMs for TChiZ topology from EW SUSY (chargino, neutralino, slepton) and Higgs->inv analyses; can we cover the low mass region with prompt decays?

 * **Mono-X** : how to include mono-X searches in SModelS?
   * Study efficiencies as a function of spin and production mode
   * Implement conservative case

 * **Implement simplified pyhf likelihoods** --> Gael and Timothee
   * create simplified pyhf JSON files with [simplify](https://pypi.org/project/simplify/) tool, see also [here](https://github.com/SModelS/smodels-database/wiki/PyhfLikelihoods) 
   * compare them against full ones, see [ATL-PHYS-PUB-2021-038](https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PUBNOTES/ATL-PHYS-PUB-2021-038/)
   * add switch in SModelS to use either full of simplified JSON likelihoods

 * **Likelihoods from exp+obs upper limits** --> WW and Timothee
   * implement feature
   * use optimized truncation from Leo 

 * **Implement joint likelihoods** in SModelS (add feature for analyses correlation matrix)
 
   * Get likelihoods from individual analyses as function of signal strength

     * how to build a combined likelihood function to be accessed after theory predictions? 

     * introduce likelihood object

   * Numerical maximization of "heterogeneous" joint likelihoods
   
   * Copula functions may be used to model correlations between analyses

   * Generalize statistical procedure to deal with multiple signal strengths

   * Revise combination criteria: sqrts, experiment, constraints + info if hadronic or leptonic for topologies with tops; allow commbination of prompt and long-lived

 * **Aggregation algorithms**

   Storing and directly using the inverse of the covariance matrix speeds up the code by a factor 10!
 
   * Document aggregation algrorithm and its usage on the database wiki

   * Set small correlations to zero:

     1. do we gain in CPU performance? 

     2. try to split off SRs with small correlations from large covariance matrix to get a smaller cov.M times product of approx. uncorrelated likelihoods
 
     3. up to what size may one neglect correlations before loosing in precision?

   * try different types of distance measures (min, max, mean) between sets of SRs
   * think about using Fisher information for aggregation
   * generalize from symmetric to asymmetric uncertainties (variable Gaussian approach, cf Lilith)

