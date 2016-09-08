= Code ToDo List =

== TODO ==
  * chi2 for EM (JS)
  * Clean repo for release (WW,AL)
 
== TODO for 1.2 ==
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
== Done ==
  * Bug fixes (AL,WW)
  * Updated installation scripts (WW)
  * Implement multicore in runSModelS.py (WW,UL)
  * Unit tests (WW,SK->13TeV)
  * Fix Database validation (AL)
  * Printout facilities (AL,JS)
  * Include NLLfast 13 TeV (WW)
  * Database pickling (or simply impose force_load='txt' in browser and remove light database) (WW)
  * fix memoize memory leak (WW)
