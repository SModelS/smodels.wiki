#acl +Known:read,write,revert -All:write,read Default
== People: ==
||'''theory''' ||'''experiment''' ||
||SuK - [[SuchitaKulkarni|Suchita]] ||UND - [[UrsulaLaa|Ursula]] and [[DorisProschofsky|Doris]] ||
||AL - [[Andre Lessa|Andre]] ||WW - [[walten|Wolfgang]] ||
||SK - [[SabineKraml|Sabine]] || ||


== To do list: ==
'''1st Priority to do list'''

 *  Make small fixes in Factory and SMSResults.exist (UND)
 * "Loop" regression test  (Tx -> Decomposition -> Tx) [done for 15 easier cases] (UND, WW)
 * SLHA vs LHE test (SuK)
 * Reproduce exclusion curves
  * generate SLHA grid files (WW)

---- /!\ '''Edit conflict - other version:''' ----
  * run SMS code and generate exclusion curves (AL, SuK): done [[attachment:alphaT8TeV_T2bb.png]]

---- /!\ '''Edit conflict - your version:''' ----
  * run SMS code and generate exclusion curves (AL, SuK): done [[attachment:alphaT8TeV_T2bb.png]]

---- /!\ '''End of edit conflict''' ----

'''2nd Priority to do list'''

 * Check the SUS-12-022 update (WW)
 * Generalize code to any number of intermediate masses (AL,UND)
 * Add MC error and automatic nevt selection (AL)
 * Decide which sigmacut value to use in case of SLHA decomposition + compression:
   * Since with compression several elements with tiny sigma*BR can be combined into one, reliable results require a much smaller value of sigmacut. Which value to use? A very small value is not acceptable (running time becomes ~infinite).
 

'''CodeToDoList'''

'''Other Code !ToDos:'''

 * Add the ATLAS results, use the new dictionary facility, see the ATLAS_CONF_2013_024 example (UND)
 * Follow up on CMS approvals, (SUS-12-023, SUS-13-011, SUS-13-009, SUS-13-008, SUS-13-004, ...), https://indico.cern.ch/getFile.py/access?contribId=0&resId=0&materialId=slides&confId=254130 (WW)
 * In SmsDictionary add '''all''' feynman graphs that correspond to a certain Tx topology. Use smodels:/data/feyn/T*.py, adapt them (UND)
 * once out, add the simple exclusion limits of the new RPV results to the database: 13-010, 13-005. Approval: 10th may. (UND)
 * Make SMS getUpperLimit more fault-proof: fix dictionary-based interpolation. Always return None if masses are out-of-bound (WW)
 * make it possible to add results in which e.g. the mother is kept constant (WW)
 * harmonize the interpolation methods in the histogram / dictionary based approaches, getUpperLimits interpolates in different ways now (WW)
 * Turn off pythia decays in case of SLHA decomposition (to save time)

'''Other Other !ToDos:'''

 * Clean up svn
 * port the walkding to smodels (WW) (started: see here: http://smodels.hephy.at/pmssm-cgi/list_results.py)
 * Have one account for all accesses, wiki, svn etc for all the users (WW)
 * Increase the structure in the svn repository (WW?)
 * Create automatic webpages describing the functions for the code (SuK) Use [[http://docutils.sourceforge.net/|Docutils]]
 * Update .tex file (AL)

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
 * Test database access (reproduce 2D histograms) (UND, WW)
 * The current analysis limits do not specify which ones are applicable for 8 TeV and which are applicable for 7 TeV (AL)
 * Implement compression in SLHA decomposition (AL)
 * Quantify condition violation (True/False -> [0.,1.]) (AL)
 * Check SMSanalyses.py (AL, SuK)
 * Update SMSAnalysesFactory for new code structure (GTop does not have branches anymore) (WW,UND)
 * Include e's and mu's (AL)
 * Code structure (superelement) (AL)
 * add TChiChipmStauL to SmsDictionary. Use /data/feyn/T*.py, modify a similar case for your needs (UND)
 * Check that all results are indeed in pb, check e.g. the weakino 8 tev case (UND) (corrected for Weakinos8TeV and MultiLepton8TeV)
 * Include mass-compressed topologies and invisible-compressed topologies (AL)
 * Improve mass combination (AL)
 * Figure out how to work with ATLAS histograms (wrong bin sizes, non-fixed bin width, non-square grid) (WW)
 * Implement bilinear interpolation for dictionaries (UND,WW)
 * Check the puppet master's backup: lxhephy:/.pr
