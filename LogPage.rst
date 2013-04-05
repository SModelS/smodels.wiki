#acl +Known:read,write,revert -All:write,read Default 

== People: ==
 * SuK - Suchita (theory)
 * AL - Andre (theory)
 * SK - Sabine (theory)
 * UND - Ursula und Doris (experiment)
 * WW - Wolfgang (experiment)

== Code Log: ==

=== 3-26-2013 ===
 * Renamed branch variable: vertins -> vertparts ("vertex particles") (AL)

 * Increased number of vertices by 1 (to include the LSP stable vertex) and number of entries in verparts by 1 (now it ends with 0, for LSP) (AL)

 * Weight was changed from array to dictionary with entries "7 TeV" and "8 TeV" (any number of entries/keys may be added by the user) (AL)

 * Modified the Equalxx methods (AL)

 * Added the masscomp variable to EAnalysis to be used when combining elements with similar masses at the matching procedure (AL)

 * Changed .constraints to .results in the EAnalysis class (AL)

 * Modified matching procedure. Now in 3 steps (AL): 
  0. When reading the events and generate the topology list -> only combine weights for elements with identical particles and masses (identical means =, while similar means ~)
  1. Add all elements generated during events to the analysis elements (from Analysis.results) -> only combine weights with particles matching the Analysis element and identical masses
  2. Get all masses appearing in all elements of a single Analysis and generate a dictionary for equivalent masses, using the analysis-dependent mass comparison. The dictionary groups all equivalent masses and replace them by their averaged mass (with options for standard mean or harmonic mean). The grouping still is sensitive to the order in which equivalent masses appear! But each mass only "belongs" to a single group (which one is order dependent)
  3. Using the dictionary, the mass entries in each element of the Analysis are combined if they belong to the same averaged mass group. As a result a common mass list (using the averaged masses) is generated for all elements.

 * Included Suchita's cross-section code at LO (added SMSxsec.py file) (AL)



=== 04-03-2013 ===
 * Included a new file (SMSgetlimit.py) with a function to get the experimental results from the histogram files. Right now it can only access the "2012" limits, but it can be easily generalized later. It does assume that all root files follow a '''SPECIFIC STRUCTURE''' (all are named sms.root and the histogram names are "limit_Txxx") (AL)
 * Included a new entry in SMSanalyses.py (T2-type) which has the histogram information in the format needed by the GetPlotLimit function (AL)
 * Slightly modified the SMSmain.py file, to call the new GetPlotLimit function (AL)
 * Tried to include a bit more of information in the SMSmain output and make it more human-readable (AL)

=== 04-05-2013 ===
 * Added a new function to SMSResults (getx('analysis')) which returns a dict {Tx: [x1, x2,...]} with all available x values for one intermediate sparticle. (UND)
 * SMSResults: added methods: getJournal, getBibtex, getFigures, getSqrts, getConditions, getCheckedBy, getRequirement. (WW)
