#acl +DeveloperGroup:read,write,revert -All:write,read Default 

= Michael Traub =

== TODO ==
 * impliment decay, productionmode, etc for ExpTopogy-object
 * In the database, is TChiWZon (ATLAS_CONF_2013_035) exactly as TChiWZ? If yes, please harmonize naming
   to TChiWZ. In ATLAS_CONF_2013_035: whats the factor 71 in TChiWZoff?
 * in info.txt: add units to sqrts and lumi:
  * sqrts: 8.0 TeV
  * lumi: 19.5 fb-1
  * make it case insensitive and fault tolerant
 * in info.txt: add a field that defines the units of the upper limit histograms:
  * upperlimits_units: fb
 * Is it already possible to have comments in the info.txt file? E.g.
  * exclusions: T6ttHHD175 300 511 535 # exclusion limits, in GeV ....
  * If not, please implement. Within the framework, comments should simply be ignored.
 * Add a flag in convert.py: If set to True, then add a comment to every line in info.txt, explaining what this field is all about. In case a field is supplied more than once, add the comment only in the first appearance of this field.
  . Summaryplots code should be based on smodels/experiment wherever it makes sense.
 * Look through the 2011 analyses, and describe the results in terms of constraints and conditions. Add the info to the database.
 * Write unit tests for the slhaDecomposer, lheDecomposer, lheReader, smsResults, clusterTools, particleNames, theoryPrediction.
 * rename "run" to "analysisGroup"
 * rename SUSY_xx_yyyy -> ATLAS_SUSY_xx_yyyy, SUSxxyyy -> CMS_SUS_xx_yyy
 * rename 8TeV -> CMS8TeV, 2012 -> CMS2012, etc. Make sure smodels also knows of the new runs.

== Done ==
 * implimented ATLAS SUSY-2013-08
 * implimented ATLAS SUSY-2013-09
