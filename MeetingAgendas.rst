''' Agendas for Grenoble SModelS Fest I: 15-19 Sept, 2013'''

'''People present:''' WW, Andre, Ursula, Doris, SuK, SK, WM


'''Code Development'''

  * Status review - an introduction to where we stand
    * Overall code structure
      * Theoretical predictions (main objects/methods) (AL)
      * Experimental results (interpolation, limit getting) (UnD)
    * Recent updates (arbitrary interpolation, ROOTless version, new objects) (all)

  * Validation
    * Regression tests review
    * Regression tests future

  * Code Cleaning
    * Numerical evaluation of constraints conditions (AL,WM)
    * Cross-section info (!XsecInfo)  (AL)
    * Remove obsolete objects/methods (WM)
    * Template code (SMSmain)
    * Refactoring

  * Algorithm Improvements
    * Sigmacut
    * Interpolation (?)
    * Profiling (?)

  * User Interface
    * Friendly interface (semi-graphical?)
    * Additional functions for simple code applications
      * Getting results for one analysis
      * Getting results for one topology
      * Get results for the 'most sensitive' topology
      * Get results for the lowest mass combination
    * Easier looping structure and output as an array/dictionary of the code
    * Automated installation
    * Friendly wiki page (public?)

  * Conceptual Improvements
    * Calculation of theoretical uncertainties (?)
    * Use of expected upper limit

  * Mid-to-Long Term Improvements
    * Inclusion of ''theoretical'' SMS results
    * Use of efficiencies
    * R-even (non-SM Higgs) decays
    * Likelihoods?
    * RPV
    * include asymmetric decays

'''Physics (and others)'''

 * Pioneer scan results
   * Cache interpolation?
   * What is missing?
   * What needs to be checked?

 * Applicability of the SMS approach, what we can say and what not
   * Compilation of SMS kinematical studies
   * Full sim comparison?

 * UED plans

 * Coordinate effort, where do we fit? (an overview before CERN workshop)



----------

'''Questions:'''
  * The Vienna T2 does not have a global filesystem. This seems needed to me (WW), though, when running 
    smodels with anaconda (anaconda is big). Does Grenoble or Sao Paolo have a cluster with a global filesystem?


'''Comments:'''

  * Suggestion: Create an object that will describe the event- will include a higher level structure that contains the branches together.
 * How to proceed with reproducing experimental results, does Wolfgang have any grid or good suggestions about how to proceed?
 * Add a regression test to make sure that the topology structure does not break
  * start with SLHA file containing single topology and see is SModelS returns it
 * Add regression test to compare SLHA based decomposition with event based decomposition
 * Drawbacks of efficiency maps approach - Wolfgang has some thoughts about it?

 * What has been done about contacting the conveners?
  * List of the results given and the process is in progress
