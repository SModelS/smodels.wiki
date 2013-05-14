#acl +Known:read,write,revert -All:write,read Default
== People: ==
|| '''theory''' || '''experiment''' ||
|| SuK - [[SuchitaKulkarni|Suchita]] || UND - [[UrsulaLaa|Ursula]] and [[DorisProschofsky|Doris]] ||
|| AL - [[Andre Lessa|Andre]]  || WW - [[walten|Wolfgang]]  ||
|| SK - [[SabineKraml|Sabine]] || ||

== To do list: ==

'''Temporary to do list:'''


 * Include e's and mu's (AL)
 * Catch up with UND analyses (AL,SuK)
 * Quantify conditions (AL)
 * Reproduce exclusion curves?
 * SLHA decomposition (+ turn off pythia decays)
 * Add MC error and automatic nevt selection
 * Move LHE reader to distinct unit
 * element = list[i]
 * "remove" global




'''Fundamental code parts:'''


 * Add the ATLAS results, use the new dictionary facility, see the ATLAS_CONF_2013_024 example (UND)
 * Create regression tests for the results database (UND)
 * Check the matching code between Andre's decomposition and CMS topology names, create regression tests (UND)

'''Essential results:'''

 * Identify the experimental results that are mission-critical; add all the necessary info in the Grenoble language to the database; validate these results in our database (all?) 
 * Follow up on CMS approvals, (SUS-12-023, SUS-13-011, SUS-13-009, SUS-13-008, SUS-13-004, ...) (WW)
 * In SmsDictionary add '''all''' feynman graphs that correspond to a certain Tx topology. Use smodels:/data/feyn/T*.py, adapt them (UND)
 * once out, add the simple exclusion limits of the new RPV results to the database: 13-010, 13-005. Approval: 10th may. (UND)


'''Important code improvements:'''

 * Make SMS getUpperLimit more fault-proof: fix dictionary-based interpolation. Always return None if masses are out-of-bound (WW)
 * Cleanup the overall code structure:
  * Encapsulate functionality. E.g. the LHE file reader code should go into a separate unit. It has nothing to do with SMS decomposition.
  * avoid indices wherever possible. "for element in list" is both safer and more readable than for i in range(len(list)): element=list[i]
  * the "global" keyword is redundant and dangerous. just use variables in the SMSglobals namespace.
  * avoid redundant information. the number of vertices is already given in the particles dictionary. use convenience functions, if needed: def nVertices (): return len ( ... ). Convenience functions guarantee consistency.
  * Improve exception handling. If you use file handles, think about what happens when the file reaches its end.
  * Encapsulate the data into their logical components: doesnt an element consist of two branches? If so, then why are element objects members of the branch objects, and not the other way round? If I want to create an element object, why do I need a topology object and fill it with an element? 
  * think about what should be printed, when I print a topology object, an element object, etc. Makes a more enjoyable debugging.


 * Implement the third generation results in SMSanalyses.py (SuK,UND)
 * The current analysis limits do not specify which ones are applicable for 8 TeV and which are applicable for 7 TeV. Modify the output to make it more readable. Modify the SmsDictionary accordingly as well.
 * Quantify condition violation? (True/False -> [0.,1.]) (AL)
 * Add MC statistical error to theoretical predictions (so we can check if 10k events is not enough)?  (AL)
 * make it possible to add results in which e.g. the mother is kept constant (WW)
 * port the walkding to smodels (WW) (started: see here: http://smodels.hephy.at/pmssm-cgi/list_results.py)
 * harmonize the interpolation methods in the histogram / dictionary based approaches, getUpperLimits interpolates
 in different ways now (WW)

'''Other !ToDos:'''
 * Have one account for all accesses, wiki, svn etc for all the users (WW)
 * Increase the structure in the svn repository (WW?)
 * In the svn repository: can we get rid of mySMSDecomposition.py, test*.py, or move them to e.g. "test"? (UND)
  . (removed !AndreLog) (AL)
 * Create automatic webpages describing the functions for the code (SuK) Use [[http://docutils.sourceforge.net/|Docutils]]
 * Update .tex file (AL)
 * Code flexibility:
    * The code should not proceed if the input file can not be opened. Add a safety switch (AL)
    * We need more flexibility in the code? More variable access is needed. Like for example, getting total CS w/o running pythia twice (SuK) - solution, define n7_evts and n8_evts to be global variables so you can access them from anywhere or extent the return output of SMSxsec.py. PLEASE do NOT extend Wdic, it will mess up the code. 
    * Check if the input file is present and if it contains branching ratios as well. (SuK)
 * Start adding CMS RPV scenarios to the database. For a start, we only want to know the exclusion limits, no histograms yet (UND)

'''The far future''' (things to do after we have a first document)
 * Build up a database of efficiency / upper limit maps that allow us to know when we can generalize SMS results to other topologies.
 * Go from upper limits to likelihoods
 * Combinining likelihoods


'''Food for thought'''


'''Others/observations:'''

== Long Term To do list: ==
 * Addition of nested branches structure
 * Implement structure for n(Branches) > 2 and allow for Higgs(es) to decay. (Right now Higgs(es) is a stable particle)

== Done: ==
 * add TChiChipmStauL to SmsDictionary. Use /data/feyn/T*.py, modify a similar case for your needs (UND)
 * Check that all results are indeed in pb, check e.g. the weakino 8 tev case (UND) (corrected for Weakinos8TeV and MultiLepton8TeV)
 * Include mass-compressed topologies and invisible-compressed topologies (AL)
 * Improve mass combination (AL)
 * Figure out how to work with ATLAS histograms (wrong bin sizes, non-fixed bin width, non-square grid) (WW)
 * Implement bilinear interpolation for dictionaries (UND,WW)
 * Check the puppet master's backup: lxhephy:/.pr
