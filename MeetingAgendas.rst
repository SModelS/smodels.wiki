''' Agendas for Grenoble SModelS Fest I'''

'''People present:''' WW, Andre, Ursula, Doris, SuK, SK, WM


 * '''Code Development'''

  * Status review - an introduction to where we stand
    * Overall code structure
      * Theoretical predictions (main objects/methods) (AL)
      * Experimental results (interpolation, limit getting) (UnD)
    * Recent updates (arbitrary interpolation, ROOTless version, new objects) (all)

  * Validation
    * Regression tests
    * Comparison with full sim (?)

  * Code Cleaning
    * Numerical evaluation of constraints conditions (AL,WM)
    * Cross-section info (XsecInfo)  (AL)
    * Remove obsolete objects/methods (WM)

  * Algorithm Improvements
    * Interpolation (?)
    * Profiling (?)
    * Sigmacut

  * Conceptual Improvements
    * Calculation of theoretical uncertainties (?)
    * Use of expected upper limit
    * User interface


 * Update SMSmain.py - include the newer auxilliary functions, kick out the obsolete methods etc. cleanup; we should be able to use SMSmain.py as a template
 * Analyses implementation review
 * Regression tests review
 * Current discrepancy between EW cross-sections -- Done, regression tests performed
 * Code architecture
 * Improving Sigmacut treatment
 * Kick out ROOT from the infrastructure? -- Done, Doris implementation
 * Building a simpler user interface
 * Additional functions for easier code applications
  * Getting results for one analysis
  * Getting results for one topology
  * Easier looping structure and output as an array/dictionary of the code
  * Get results for the 'most sensitive' topology
  * Get results for the lowest mass combination
  * Methods for getting various 'not tested' cross-sections
 * Building a virtual environment?
 * Applicability of the SMS approach, what we can say and what not.
 * Possible improvements, future improvements, efficiency maps,  application to UED
 * Comparison studies with fastsim, any ideas, tests, questions?
 * Co-ordinate effort, where can and do we fit - an overview before CERN workshop

----------
'''Meeting date:''' 14- May - 2013 <<BR>>

'''People present:''' WW, Andre, UnD, SuK, WM

'''To be discussed:'''

 * Code architecture
  * The concept of central database: branch, topology and element
  * Current structure: Global topology object, has two branches, each branch has an array of mass/particles, simpler to reorder branches when comparing two topologies, for SLHA based decomposition might be useful to keep separate two branches
  * Suggestion: Create an object that will describe the event- will include a higher level structure that contains the branches together.
 * The sigmacut issue. Do we want to switch to cutting on the number of elements? Lets thing about the algorithmic complexity of the code.
 * Wiki pages organization
 * How to proceed with reproducing experimental results, does Wolfgang have any grid or good suggestions about how to proceed?
  * We are testing the experimental results access - reproduce the colored grid in SMS results
  * We are testing the reference cross-section generation - reproduce the exclusion curve
  * We do NOT test the decomposition itself at the moment
 * Add a regression test to make sure that the topology structure does not break
  * start with SLHA file containing single topology and see is SModelS returns it
 * Add regression test to compare SLHA based decomposition with event based decomposition
 * Next round of results inclusion in the database for UnD, while SuK and Andre catches up with UnD?
 * We don't think of RPV within SModelS philosophy right now, we don't have to rush to add those results in database on priority.
 * SLHA based decomposition
 * Drawbacks of efficiency maps approach - Wolfgang has some thoughts about it?
 * Can we start thinking about approximate likelihoods?
 * What has been done about contacting the conveners?
  * List of the results given and the process is in progress
