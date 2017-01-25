#acl +DeveloperGroup:read,write,revert -All:write,read Default
<<LockedPage()>>

= Code ToDo List =

Other todo lists: DatabaseToDo, DocsToDo

== TODO for 1.1.0 ==
  * Check Installation and deployment instructions:
      * SL7 (SK)

== TODO for 1.1.1 ==
  * add toolBox.py to end of setup.py (to show installation summary and confirmation)
  * add pions to particles.py (to be confirmed, maybe even in 1.1.0 )
  * offer an option to select only results for which expected values are defined (WW)
  * Check docstrings and delete commented out code (low priority, not sure if we will really manage to do this)
  * Can we add the cpp interface?
  * python3 ? 

== TODO for 1.2 ==
  * Maybe instead of a time limit, we can do sth smarter, and start with simple decays, and after the
    alarm clock rings, we continue with the simpler elements?
  * create *.rst for tools from running them with '-h'
  * make possible to disable fastlim results, just like superseded
  * checkout NNLLfast
  * try dill and pickle-gzip
  * Dont read T*txt files twice in txnameObj
  * Add warning about single mass plane results
  * Allow for asymmetric errors in bg estimate
  * Understand the negative efficiencies in the interpolation 
  * Deal with "di-offshell" topologies in data preparation, see ATLAS-CONF-2012-166/T6bbWWoff and Andre's email, dating to dec 26.
  * Increase tol in txnameObj.find_simplex
  * auto-compile tools
  * Add toolbox to smodelsTools
  * ANSI colors for printer
  * Can we use C containers for database objects?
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
  * Add automated SLHA/LHE file detection
  * Maybe construct a matrix that shows which signal regions can be combined trivially?
  * Printing configuration of topologies (-> simplified models)
  * Add browserGUI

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
