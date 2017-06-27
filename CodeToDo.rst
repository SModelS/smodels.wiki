#acl +DeveloperGroup:read,write,revert -All:write,read Default
<<LockedPage()>>

= Code ToDo List =

Other todo lists: DatabaseToDo, DocsToDo, PhysicsToDo

== For 1.1.2 ==
  * update nllfast and nnllfast
  * update/rename slha files in inputFiles/slha (any)
  * move tarball creator to smodels-utils (WW)
  * compilation-on-demand (WW)
  * add progress-bar, small pickle files, maybe zero-remover (WW)
  * pip, github (WW)
  * are numerical uncertainties in the interpolation still an issue? (WW)

== Proposal for 1.1.1 ==
  * test new nllfast grids (UL?)
  * test pythia8 (SuK)
  * add toolBox.py to end of setup.py (to show installation summary and confirmation) (AL)
  * add slha format printout (UL)

== Done for 1.1.1 ==
  * Fix bug in UncoveredClassifier (UL, AL, WW)
  * python3 (WW)
  * build system for pythia8 (WW)
  * refactorize nllfast code (WW)
  * offer an option to select only results for which expected values are defined (WW)
  * Increase tol in txnameObj.find_simplex (WW) [master] (not done, because it is a non-trivial change, as points would then fall into several simplices)
  * use latest nllfast grids (WW) [nllfast_updates]
  * Add toolbox to smodelsTools (WW) [master]
  * Fast pickling (WW) [fastPickle]
  * Add automated SLHA/LHE file detection (WW) [master]
  * Dont read T*txt files twice in txnameObj (WW) [fastPickle]
  * cpp interface (WW) [cpp]
  * pythia8 interface (WW) [pythia8]
  * create *.rst for tools from running them with '-h' (WW) [pythia8]
  * ANSI colors for printer (WW) [master]
  * add pions to particles.py (UL) [master]

== TODO for 1.1.2 ==
  * Check docstrings and delete commented out code

== TODO for 1.2 ==
  * Maybe instead of a time limit, we can do sth smarter, and start with simple decays, and after the
    alarm clock rings, we continue with the simpler elements?
  * make possible to disable fastlim results, just like superseded
  * checkout NNLLfast
  * Add warning about single mass plane results
  * Allow for asymmetric errors in bg estimate
  * Understand the negative efficiencies in the interpolation 
  * Deal with "di-offshell" topologies in data preparation, see ATLAS-CONF-2012-166/T6bbWWoff and Andre's email, dating to dec 26.
  * auto-compile tools
  * Modify and polish the output interface 
  * Polish and recheck the python, xml and summary.txt printers, they go public
  * build database in parallelized fashion
  * parallelize more smartly
  * Check the difference in interpolation
  * introduce improvements for regular grids, maybe the interpolation becomes faster still?
  * Parallelize convert.py
  * Reduce memory footprint of database
  * Monitor efficiency of interpolation cache
  * Fix extrapolation inconsistency
  * Can we make the memory footprint of the database smaller by removing the parts of the data that cannot be used because they dont fulfill the kinematical constraints of the simplified model?
  * Do not interpolate between zeroes, be smarter when building up the simplices
  * Add expResultObj.getEfficiencyMapFor convenience function
  * Maybe construct a matrix that shows which signal regions can be combined trivially?
  * Printing configuration of topologies (-> simplified models)
  * Add browserGUI
  * Maybe add an option to compute 'highest available order' cross section (e.g. NLL but if not available, like for a lot of EW, NLO or else LO)
  * Check number of events=10000 for NLL: there are no events used here to compute a cross section?

== Done ==
  * Mac Sierra (AL)
  * Ubuntu 16.04 (AL)
  * Modify the bibtex reference file to include references to new analysis  
      * one Fastlim bibtex, one SModelS bibtex (SuKu)
  * change log level in modelTester.py:240 (WW)
  * Check comment field when overwriting xsections (SuKu)
  * Check xsection computer in parallel mode (WW)
  * clean up globalInfo.txt (WW)
  * Clean repo for release (WW,AL)
  * Check Installation and deployment instructions:
      * Ubuntu (AL)
      * Mac/Anaconda (AL)
  * send tarball (WW)
  * remove unvalidated results automatically (WW)
  * move browserGUI (WW)
  * Revalidate the database (SuKu, Dec 19)
  * Ask fastlim authors for usage of their efficiency maps (SK)
  * Check printers (AL)
  * chi2 for EM (JS)
  * Finalise Jory's chisq code, 
      * the code should include only efficiency maps calculations
      * the code output should be formatted 
      * include interface to runSModelS.py 
  * Bug fixes (AL,WW)
  * Updated installation scripts (WW)
  * Implement multicore in runSModelS.py (WW,UL)
  * Unit tests (WW,SK->13TeV)
  * Fix Database validation (AL)
  * Printout facilities (AL,JS)
  * Include NLLfast 13 TeV (WW)
  * Database pickling (or simply impose force_load='txt' in browser and remove light database) (WW)
  * fix memoize memory leak (WW)
