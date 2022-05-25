
*The SModelS wiki can be found at* [https://smodels.github.io/](https://smodels.github.io/)

### May 2022 activities and ongoing projects summary :

 * SModelS v2.2.x
   - combo_fixes and develop to become official release .... when?
   - bug fixes: negative r-values, r_combined >> sum of r's
   - do physics study and paper once v2.2.1 is frozen
   - new experimental feature: enable trivial covariance matrices
   - make experimental features flag a list: llhdsFromLimits, trivialCovMats

 * Learning likelihoods 
   - main people: HRG, TP, ....
   - ML pyhf llhds, provide model for fast llhd evaluation in SModelS
   - open issues: portability of e.g. ONXX models; how to store, ship, package, ....
   - also need to understand why pyhf llhds are truncated at some mu<0 and whether this should be learned or replaced by extrapolation

 * TACO
   - main people: HRG, WW, JY + now JA
   - include SK, AL in the effort, perhaps also MA
   - test correlations btw searches and measurements
   - build simplified per-analysis overlap matrix
   - Pathfinder for SModelS and/or protomodel builder
   - positive signals mode: anomaly hunt

 * Contur
   - main people: MA, JY, AB, AL, ...
   - case study of complementary constraints from searches and measurements 
   - try jets+MET measurements with complex gluino signals, crosscheck with MA5/Checkmate (AL+MA)
   - positive signals mode: anomaly hunt (JB et al)

 * Generalized topologies (graphs)
   - main people: AL
   - should go on top of existing SModelS
   - new database format
   - map decomposition topologies with unique topologies in the DB
   - need 2-3 examples of topologies/results without Z2 assumption
   - missing topologies format ???

 * UV completion of protomodels
   - main people: JG, AL
   - JG to do UV model builder
   - provide non-trivial protomodel examples for testing

 * ADL 
   - main people: SS, WW
   - provide standalone validation code for ADL people
   - efficiency map production

 * Statistics package
   - main people: JA, WW
   - task: make standalone repository for likelihood calculations and combinations
   - step 1 is refactoring, step 2 integration into SModelS and MA5
   - timescale: couple of months


 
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

