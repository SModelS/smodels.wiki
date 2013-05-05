#acl +Known:read,write,revert -All:write,read Default
== People: ==
|| '''theory''' || '''experiment''' ||
|| SuK - [[SuchitaKulkarni|Suchita]] || UND - [[UrsulaLaa|Ursula]] and [[DorisProschofsky|Doris]] ||
|| AL - [[Andre Lessa|Andre]]  || WW - [[walten|Wolfgang]]  ||
|| SK - [[SabineKraml|Sabine]] || ||

== To do list: ==
'''Fundamental code parts:'''


 * Add the ATLAS results, use the new dictionary facility, see the ATLAS_CONF_2013_024 example (UND)
 * Create regression tests for the results database (UND)
 * Check the matching code between Andre's decomposition and CMS topology names, create regression tests (UND)

'''Essential results:'''

 * Identify the experimental results that are mission-critical; add all the necessary info in the Grenoble language to the database; validate these results in our database (all?) 
 * Follow up on CMS approvals, (SUS-12-023, SUS-13-011, SUS-13-009, SUS-13-004, ...) (WW)
 * In SmsDictionary add '''all''' feynman graphs that correspond to a certain Tx topology. Use smodels:/data/feyn/T*.py, adapt them (UND)


'''Important code improvements:'''

 * Make SMS getUpperLimit more fault-proof: fix dictionary-based interpolation. Always return None if masses are out-of-bound (WW)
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
 * The code should not proceed if the input file can not be opened. Add a safety switch (AL)
 * We need more flexibility in the code? More variable access is needed. Like for example, getting total CS w/o running pythia twice (SuK)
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
 * Check the puppet master's backup: lxhephy:/.private/.snapshots/ (WW)
 * Implement the NLO cross-sections, current code is LO xsecs (SuK)
 * Verify implementation of T2tt (check experimental analyses and verify charge and/or other assumptions) (AL)
 * Include units for masses and cross-sections in output (all). WW: here's what I propose we use (I installed everything on the smodels machine, but see also http://home.scarlet.be/be052320/Unum.html)
 * For the ListOfAnalyses page, include the list of figures corresponding to each topology listed
 * Ask 12-022 if we understand them correctly with their factor of 2 in the ~lL case; does it mean they had simulated also the one-lepton cases and now they correct their A*epsilons for it? [Mail sent, now need to wait for answer] (WW)
 * Include function SMSResults.exists and "getBininfo" functions in SMSResults (WW)
  . (right now a fixed bin width = 20 GeV is assumed for all histograms for the binned mass combination)
 * Make sure UND know how to access the results (WW,UND)
 * Why does SMSanalyses talk about "analyses", not about "results"? (AL) -> By "analyses" I strictly mean a list of results (aka plots) with a common global topology. Each "result" in this list should have a one-to-one correspondence to a plot (see updated syntax in SMSanalyses.py)
 * Write function which goes to a specific plot and get the result for a specific mass array ((m1,m2,m3..),(mA,mB,mC,..)) (AL)
 * Discuss how to treat conditions and constrained elements/results
  . > Done case by case at the database level and then automatize to generate the SMSanalyses file (WW,UND) > Done case by case directly at the SMSanalyses file level for double checking (AL, SuK)
 * Discuss how to combine masses at the results level:
  . > Generate theoretical histogram with binning identical to the plot histograms (AL)
 * Add 50k events switch to Walkding (WW)
 * Remove the pdg id queries from the topology matching code (UND)
 * Implement regression tests (UND) (testmySMS.py)
 * Check T2tt results in detail versus Walkding (AL, SuK) The results of the comparison are listed [[DecompositionChecks|here]]
 * Keep a dictionary for the translation like T1 = this Andre topology and this Andre element (do a wiki page?) look up the example sent by Andre (but put up the CMS label column first) [[attachment:SMStable.pdf]]. I will start the effort here: SmsDictionary
 * Theoretical histograms for mass combination (AL)
 * SuK suggests: The log file should remain at the root level however should be called just a log file not !AndreLog. Everyone should list their contribution/technical changes in the code in the log file.
  * WW replies: we have the svn log and the LogPage. I dont think we need a third logging facility. Agreed?
   * Removed !AndreLog. From now on all changes should be listed in the Log page and/or svn log (AL)
 * Add SLHA files to DecompositionChecks (UND)
 * Change element notation to extended bracket format (AL)
 * Correct output in !GetPlotLimits for cases where limits do not apply > Updated SMSHelpers.getUpperLimitAtPoint (AL)
 * Function interpolation for experimental limits in case of intermediate mass scales (UND)
 * Set up a proposal for DESY talk (SuK writes it, SK, AL, WW revise it) SuK the talk proposal is [[DesyTalk|here]]
 * Follow up on squark antisquark production implementation in NLLfast - in the gluino decoupling limit only squark-antisquark processes contribute (SuK)
