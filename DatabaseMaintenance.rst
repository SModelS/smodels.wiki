#acl +DeveloperGroup:read,write,revert -All:write,read Default
<<LockedPage()>>



||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-05/|ATLAS-SUSY-2013-05]]||[[smsDictionary#T2bb|T2bb]]<<BR>>[[smsDictionary#T6bbWW|T6bbWW]]<<BR>>[[smsDictionary#T6bbWW|T6bbWW]]||Eq(mother,x)_Eq(lsp,y)<<BR>>Eq(mother,x)_Eq(lsp,y)_Eq(inter,y+5.0)<<BR>>Eq(mother,x)_Eq(lsp,y)_Eq(inter,y+20.0)||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-05/figaux_04.png|Fig.(aux) 4]]<<BR>>[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-05/figaux_08a.png|Fig.(aux) 8a]]<<BR>>[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-05/figaux_08b.png|Fig.(aux) 8b]]||[[http://hepdata.cedar.ac.uk/view/ins1247462/d32|OBS]]<<BR>>[[http://hepdata.cedar.ac.uk/view/ins1247462/d37|OBS]]<<BR>>[[http://hepdata.cedar.ac.uk/view/ins1247462/d38|OBS]]||[[http://hepdata.cedar.ac.uk/view/ins1247462/d1|OBS]][[http://hepdata.cedar.ac.uk/view/ins1247462/d3|+]][[http://hepdata.cedar.ac.uk/view/ins1247462/d2|-]][[http://hepdata.cedar.ac.uk/view/ins1247462/d4|EXP]][[http://hepdata.cedar.ac.uk/view/ins1247462/d5|+]][[http://hepdata.cedar.ac.uk/view/ins1247462/d5|-]]<<BR>>[[http://hepdata.cedar.ac.uk/view/ins1247462/d19|OBS]][[http://hepdata.cedar.ac.uk/view/ins1247462/d21|+]][[http://hepdata.cedar.ac.uk/view/ins1247462/d20|-]][[http://hepdata.cedar.ac.uk/view/ins1247462/d22|EXP]][[http://hepdata.cedar.ac.uk/view/ins1247462/d24|+]][[http://hepdata.cedar.ac.uk/view/ins1247462/d23|-]]<<BR>>[[http://hepdata.cedar.ac.uk/view/ins1247462/d25|OBS]][[http://hepdata.cedar.ac.uk/view/ins1247462/d27|+]][[http://hepdata.cedar.ac.uk/view/ins1247462/d26|-]][[http://hepdata.cedar.ac.uk/view/ins1247462/d28|EXP]][[http://hepdata.cedar.ac.uk/view/ins1247462/d30|+]][[http://hepdata.cedar.ac.uk/view/ins1247462/d29|-]]||




=== how to read this: ===
 . "OK" means the value or plot in the database is up to date and can be found on PhysicsResultsSUS
 . "NA" means that there is no line for this information available in the info.txt, followed by "OK" the data is also not available on PhysicsResultsSUS
 . "no entry" means that there is a line reserved for, for example "publishedData", but it contains no value (just blanks)
 . ">" means that the left hand side is the name of the plot/topology in the database while the right hand side is the name for the same plot on PhysicsResultsSUS
 . i hope the remaining notes are self-explanatory
 . changes in database indicated by "-> corrected in convert.py" are not yet available on the server, but should be by next week (written on 12. Sept 2014)
 . update: changes in 8TeV database indicated by "-> corrected in convert.py" are available up to SUS13019 (written on 30.09.2014)

=== what to do: ===
 . if lines are missing, please add them, so that every info.txt has the following content:
  . - sqrts: '''if you make it a float the unit will be added automatically but also a string 8.0*TeV will be OK'''<<BR>> - lumi: '''if you make it a float the unit will be added automatically but also a string 20.3/fb will be OK'''    <<BR>> - pas:    <<BR>> - URL: <<BR>> - published data: True/False    <<BR>> - axes:    <<BR>> - constraint:  one line for every topology  <<BR>> - condition:  one line for every topology  <<BR>>  - fuzzycondition:  one line for every topology  <<BR>>  - category:  one line for every topology  <<BR>> - checked:  ("not yet assigned" ?)  <<BR>> - lastUpdate: JJJJ/MM/DD    <<BR>> - private: True/False or yes/no or 1/0    <<BR>> - prettyname: (use the PAS )   <<BR>> - branchcondition: (symmetric branches)   <<BR>> - limit_unit:  (do we want this?)  <<BR>>

 . optional fields:
  . - arxiv:    <<BR>> - publication:     <<BR>> - comment:    <<BR>> - contact:   <<BR>> - superseded_by:   <<BR>> - supersedes:    <<BR>>

 . if you find the following:
  . - journal -> change to publication    <<BR>> - private_topologies -> for the moment let's ignore this    <<BR>> - x: -> can be removed, old stuff    <<BR>> - dictionary: -> can be removed, old stuff     <<BR>>

 . what about these guys:
  . - figures    <<BR>> - order    <<BR>> - requires    <<BR>> - missing    <<BR>> - bibtex    <<BR>>

----------
== future work flow ==
 * run a script that creates a standardized entry in the database:
  . - folder structure + dummies
  . - template for convert.py
  . - link to Standardizer.py
  . - template for names.txt in /orig
 * implement analysis
 * run script to create twiki entry
 * run validation procedure:
  . - check if slha files are available for the corresponding topology
  . - create the data grid
  . - create the plots and store them in the database
  . - add the plots to the twiki
 * add analysis to PrivateListOfAnalyses
 * when it's checked and the validation is correct, add it to ListOfAnalyses and set the checked field

----------
== ATLAS8TeV ==
=== available data - overview ===
||'''Analysis''' ||'''Topologies''' ||'''upper limits on <<BR>> production cross section''' <<BR>> Figure | public data (txt file) ||'''exclusion lines''' <<BR>> Figure | public data (txt file) ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2012-105/|ATLAS_CONF_2012_105]] ||[[SmsDictionary#T1tttt|T1tttt]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2012-105/fig_03.png|Fig. 3]] | NO ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2012-105/fig_03.png|Fig. 3]] | NO ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2012-166//|ATLAS_CONF_2012_166]] <<BR>> ss_by: ATLAS_CONF_2013_037 ||[[SmsDictionary#T2tt|T2tt]] <<BR>> [[SmsDictionary#T6bbWW|T6bbWWC150]] <<BR>> [[SmsDictionary#T6bbWW|T6bbWWx200]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2012-166//figaux_03.png|Fig.(aux) 3]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2012-166//figaux_04.png|Fig.(aux) 4]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2012-166//figaux_05.png|Fig.(aux) 5]] | NO ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2012-166//figaux_03.png|Fig.(aux) 3]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2012-166//figaux_04.png|Fig.(aux) 4]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2012-166//figaux_05.png|Fig.(aux) 5]] | NO ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-001/|ATLAS_CONF_2013_001]] <<BR>> ss_by: SUSY_2013_05 ||[[SmsDictionary#T6bbWW|T6bbWWoffD005]] <<BR>> [[SmsDictionary#T6bbWW|T6bbWWoffD020]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-001/figaux_06.png|Fig.(aux) 6]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-001/figaux_07.png|Fig.(aux) 7]] | NO ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-001/fig_03.png|Fig. 3]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-001/fig_04.png|Fig. 4]] | NO ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/|ATLAS_CONF_2013_007]] <<BR>> ss_by: SUS_2013_09 (?) ||[[SmsDictionary#T1tttt|T1tttt]] <<BR>> [[SmsDictionary#T5tttt|T5ttttLSP060]] <<BR>> T7tbtbWWC118LSP060 <<BR>> [[SmsDictionary#T1tbtb|T1tbtb]] <<BR>> [[SmsDictionary#T5WW|T5WWx200]] <<BR>> [[SmsDictionary#T6ttWW|T6ttWWLSP060]] <<BR>> [[SmsDictionary#T6ttWW|T6ttWWx200]] <<BR>> T7ChiSlep05050 <<BR>> T8ChiSlep05050 ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/fig_08a.png|Fig. 8a]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/fig_09.png|Fig. 9]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/fig_10.png|Fig. 10]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/fig_11.png|Fig. 11]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/fig_13.png|Fig. 13]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/fig_15a.png|Fig. 15a]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/fig_15b.png|Fig. 15b]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/fig_14.png|Fig. 14]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/fig_16.png|Fig. 16]] | NO ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/fig_08a.png|Fig. 8a]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/fig_09.png|Fig. 9]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/fig_10.png|Fig. 10]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/fig_11.png|Fig. 11]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/fig_13.png|Fig. 13]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/fig_15a.png|Fig. 15a]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/fig_15b.png|Fig. 15b]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/fig_14.png|Fig. 14]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/fig_16.png|Fig. 16]] | NO ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-024/|ATLAS_CONF_2013_024]] ||[[SmsDictionary#T2tt|T2tt]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-024/figaux_03.png|Fig.(aux) 3]] | NO ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-024/fig_05.png|Fig. 5]] | NO ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-025/|ATLAS_CONF_2013_025]] ||[[SmsDictionary#T6ttZZ|T6ttZZD180]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-025/figaux_10.png|Fig.(aux) 10]] | NO ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-025/fig_07.png|Fig. 7]] | NO ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-028/|ATLAS_CONF_2013_028]] ||[[SmsDictionary#TChiChipmStauL|TChiChipmStauL050]] <<BR>> [[SmsDictionary#TChipChimStauSnu|TChipChimStauSnu050]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-028/figaux_08a.png|Fig.(aux) 8a]],[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-028/figaux_08b.png|Fig.(aux) 8b]] |NO<<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-028/figaux_09a.png|Fig.(aux) 9a]],[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-028/figaux_09b.png|Fig.(aux) 9b]] |NO ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-028/fig_06a.png|Fig. 6a]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-028/fig_06b.png|Fig. 6b]] | NO ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-035/|ATLAS_CONF_2013_035]] ||[[SmsDictionary#TChiWZoff|TChiWZoff]] <<BR>> [[SmsDictionary#TChiWZon|TChiWZon]] <<BR>> [[SmsDictionary#TChiChipmSlepL|TChiChipmSlepL050]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-035/figaux_01b.png|Fig.(aux) 1b]]| [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-035/figaux_01b_PRELIMINARY.data|YES]] <<BR>>[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-035/figaux_01b.png|Fig.(aux) 1b]]| [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-035/figaux_01b_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-035/figaux_01a.png|Fig.(aux) 1a]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-035/figaux_01a_PRELIMINARY.data|YES]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-035/fig_08b.png|Fig. 8b]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-035/fig_08b.png|Fig. 8b]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-035/fig_08a.png|Fig. 8a]] | NO ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-036/|ATLAS_CONF_2013_036]] ||[[SmsDictionary#TChiChiSlepSlep|TChiChiSlepSlep050]] <<BR>> [[[[SmsDictionary#TChiChiSlep|TChiChiSlepSlepD80]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-036/figaux_01b.png|Fig.(aux) 1b]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-036/figaux_01a.png|Fig.(aux) 1a]] | NO ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-036/fig_07b.png|Fig. 7b]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-036/fig_07a.png|Fig 7a]] | NO ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-037/|ATLAS_CONF_2013_037]] ||[[SmsDictionary#T2tt|T2tt]] <<BR>> [[SmsDictionary#T6bbWW|T6bbWWC150]] <<BR>> [[SmsDictionary#T6bbWW|T6bbWWx200]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-036/fig_07a.png|Fig. 4]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-037/figaux_05.png|Fig.(aux) 5]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-037/figaux_06.png|Fig.(aux) 6]] | NO ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-036/fig_07a.png|Fig. 4]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-037/figaux_05.png|Fig.(aux) 5]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-037/figaux_06.png|Fig.(aux) 6]] | NO ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/|ATLAS_CONF_2013_047]] ||[[SmsDictionary#T1|T1]] <<BR>> [[SmsDictionary#T2|T2]] <<BR>> [[SmsDictionary#TGQ|TGQ]] <<BR>> [[SmsDictionary#T5WW|T5WWLSP060]] <<BR>> [[SmsDictionary#T5WW|T5WW050]] <<BR>> [[SmsDictionary#T6WW|T6WWLSP060]] <<BR>> [[SmsDictionary#T6WW|T6WW050]] <<BR>> [[SmsDictionary#T5tctc|T5tctcD020]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/fig_19a.png|Fig. 19a]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/fig_19b_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/fig_19c.png|Fig. 19c]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/fig_19c_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/fig_19b.png|Fig. 19b]]|  [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/fig_19b_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/fig_21b.png|Fig. 21b]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/fig_21b_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/fig_21a.png|Fig. 21a]] |[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/fig_21a_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/fig_21d.png|Fig. 21d]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/fig_21d_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/fig_21c.png|Fig. 21c]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/fig_21c_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/fig_24.png|Fig. 24]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/fig_24_PRELIMINARY.data|YES]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/fig_07a.png|Fig. 7a]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/fig_07c.png|Fig. 7c]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/fig_07b.png|Fig 7b]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/fig_08b.png|Fig. 8b]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/fig_08a.png|Fig. 8a]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/fig_08d.png|Fig. 8d]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/fig_08c.png|Fig. 8c]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/fig_10a.png|Fig.10a]] | NO ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-048/|ATLAS_CONF_2013_048]] ||[[SmsDictionary#T2bbWW|T2bbWW]] <<BR>> [[SmsDictionary#T6bbWW|T6bbWWLSP001]] <<BR>> [[SmsDictionary#T6bbWW|T6bbWWx200]] <<BR>> [[SmsDictionary#T6bbWW|T6bbWWM1300]] <<BR>> [[SmsDictionary#T6bbWW|T6bbWWC150]] <<BR>> [[SmsDictionary#T6bbWW|T6bbWWD010 (off?)]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-048/fig_13f.png|Fig. 13f]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-048/fig_13f_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-048/fig_13a.png|Fig. 13a]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-048/fig_13a_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-048/fig_13b.png|Fig. 13b]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-048/fig_13b_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-048/fig_13d.png|Fig. 13d]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-048/fig_13d_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-048/fig_13e.png|Fig. 13e]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-048/fig_13e_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-048/fig_13c.png|Fig. 13c]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-048/fig_13c_PRELIMINARY.data|YES]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-048/fig_11.png|Fig. 11]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-048/fig_06.png|Fig. 6]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-048/fig_09.png|Fig. 9]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-048/fig_08.png|Fig. 8]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-048/fig_10.png|Fig. 10]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-048/fig_07.png|Fig. 7]] | NO ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-049/|ATLAS_CONF_2013_049]] ||[[SmsDictionary#TSlepSlep|TSlepSlep]] <<BR>> [[SmsDictionary#TSlepSlep|TSlepSlepL]] <<BR>> [[SmsDictionary#TSelepSlep|SlepSlepR]] <<BR>> [[SmsDictionary#TChipChimSlepSnu|TChipChimSlepSnu]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-049/figaux_16a.png|Fig.(aux) 16a]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-049/figaux_16a_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-049/figaux_15a.png|Fig.(aux) 15a]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-049/figaux_15a_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-049/figaux_14a.png|Fig.(aux) 14a]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-049/figaux_14a_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-049/figaux_13a.png|Fig.(aux) 13a]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-049/figaux_13a_PRELIMINARY.data|YES]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-049/fig_08c.png|Fig. 8c]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-049/fig_08b.png|Fig. 8b]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-049/fig_08a.png|Fig 8a]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-049/fig_08d.png|Fig. 8d]] | NO ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-053/|ATLAS_CONF_2013_053]] <<BR>> ss_by: SUSY_2013_05 ||[[SmsDictionary#T2bb|T2bb]] <<BR>> [[SmsDictionary#T6bbWW|T6bbWWoffD005 (?)]] <<BR>> [[SmsDictionary#T6bbWW|T6bbWWoffD020 (?)]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-053/figaux_04.png|Fig.(aux) 4]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-053/figaux_07a.png|Fig.(aux) 7a]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-053/figaux_07b.png|Fig.(aux) 7b]] | NO ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-053/fig_05a.png|Fig. 5a]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-053/fig_05b.png|Fig. 5b]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-053/fig_05c.png|Fig. 5c]] | NO ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-061/|ATLAS_CONF_2013_061]] ||[[SmsDictionary#T1bbbb|T1bbbb]] <<BR>> [[SmsDictionary#T1tttt|T1tttt]] <<BR>> [[SmsDictionary#T1tbtb|T1tbtb]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-061/fig_12a.png|Fig. 12a]] |  [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-061/fig_12a_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-061/fig_12b.png|Fig. 12b]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-061/fig_12b_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-061/fig_12c.png|Fig. 12c]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-061/fig_12a_PRELIMINARY.data|YES]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-061/fig_10a.png|Fig. 10a]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-061/fig_12b.png|Fig. 12b]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-061/fig_12c.png|Fig. 12c]] | NO ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/|ATLAS_CONF_2013_062]] ||[[SmsDictionary#T5WW|T5WW050]] <<BR>> [[SmsDictionary#T5WW|T5WWLSP060]] <<BR>> [[SmsDictionary#T6WW|T6WW050]] <<BR>> [[SmsDictionary#T6WW|T6WWLSP060]] <<BR>> T7ChiChipmSlepL05050 <<BR>> T8ChiChipmSlepL05050 <<BR>> T7WWZZ05050 <<BR>> T8WWZZ05050 <<BR>> [[SmsDictionary#T6bbWW|T6bbWWoffD20]] <<BR>> [[SmsDictionary#T6bbWW|T6bbWWoffD005]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_13a.png|Fig. 13a]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_13a_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_14a.png|Fig. 14a]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_14a_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_13b.png|Fig. 13b]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_13b_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_14b.png|Fig 14b]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_14b_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_15a.png|Fig. 15a]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_15a_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_15b.png|Fig. 15b]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_15b_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_16a.png|Fig. 16a]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_16a_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_16b.png|Fig. 16b]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_16b_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_17b.png|Fig. 17b]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_17b_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_17a.png|Fig. 17a]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_17a_PRELIMINARY.data|YES]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_13a.png|Fig. 13a]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_14a.png|Fig. 14a]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_13b.png|Fig. 13b]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_14b.png|Fig 14b]] | NO  <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_15a.png|Fig. 15a]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_15b.png|Fig. 15b]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_16a.png|Fig. 16a]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_16b.png|Fig. 16b]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_17b.png|Fig. 17b]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/fig_17a.png|Fig. 17a]] | NO ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-065/|ATLAS_CONF_2013_065]] ||[[SmsDictionary#T2tt|T2tt]] <<BR>> [[SmsDictionary#T6bbWW|T6bbWWM1300]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-065/fig_07a.png|Fig. 7a]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-065/fig_07a_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-065/fig_11.png|Fig. 11]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-065/fig_11_PRELIMINARY.data|YES]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-065/fig_07a.png|Fig. 7a]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-065/fig_11.png|Fig. 11]] | NO ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-068|ATLAS_CONF_2013_068]] ||[[SmsDictionary#T2cc|T2cc]] ||??? | no data ||??? | no data ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-089/|ATLAS_CONF_2013_089]] ||[[SmsDictionary#T6WW|T6WW050]] <<BR>> [[SmsDictionary#T6WW|T6WWLSP060]] <<BR>> [[SmsDictionary#T5WW|T5WW050]] <<BR>> [[SmsDictionary#T5WW|T5WWLSP060]] <<BR>> T7ChiSlep050050 <<BR>> T8ChiSlep050050 ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-089/fig_22a.png|Fig. 22a]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-089/fig_22a_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-089/fig_22b.png|Fig. 22b]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-089/fig_22b_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-089/fig_23a.png|Fig. 23a]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-089/fig_23a_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-089/fig_23b.png|Fig. 23b]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-089/fig_23b_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-089/fig_24b.png|Fig. 24b]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-089/fig_24b_PRELIMINARY.data|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-089/fig_24a.png|Fig. 24a]] | [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-089/fig_24a_PRELIMINARY.data|YES]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-089/fig_18a.png|Fig. 18a]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-089/fig_18b.png|Fig. 18b]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-089/fig_19a.png|Fig. 19a]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-089/fig_19b.png|Fig. 19b]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-089/fig_20b.png|Fig. 20b]] | NO <<BR>>[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-089/fig_20a.png|Fig. 20a]] | NO <<BR>> ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-093/|ATLAS_CONF_2013_093]] ||[[SmsDictionary#TChiChipmHW|TChiChipmHW]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-093/fig_10.png|Fig. 10]] | YES ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-093/fig_08.png|Fig. 8]] | NO ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-04/|SUSY_2013_04]] ||[[SmsDictionary#T1tttt|T1tttt]] <<BR>> [[SmsDictionary#T5tttt|T5tttt]] <<BR>> [[SmsDictionary#T5WW|T5WW050]] <<BR>> [[SmsDictionary#T5WW|T5WWLSP060]] <<BR>> T7WZWZ050050 ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-04/fig_09.png|Fig. 9]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-04/fig_10.png|Fig. 10]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-04/fig_11a.png|Fig. 11a]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-04/fig_11b.png|Fig. 11b]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-04/fig_12.png|Fig. 12]] | NO <<BR>> ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-04/fig_09.png|Fig. 9]] | [[http://hepdata.cedar.ac.uk/resource/6095/Limits/Exclusion_per_Grid_ROOTFiles/Multijet_Gtt_limits.root|OBS/EXP]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-04/fig_10.png|Fig. 10]] | [[http://hepdata.cedar.ac.uk/resource/6095/Limits/Exclusion_per_Grid_ROOTFiles/Multijet_GttOnShell_limits.root|OBS/EXP]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-04/fig_11a.png|Fig. 11a]] | [[http://hepdata.cedar.ac.uk/resource/6095/Limits/Exclusion_per_Grid_ROOTFiles//Multijet_SM_GG_onestepCC_NE60_limits.root|OBS/EXP]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-04/fig_11b.png|Fig. 11b]] | [[http://hepdata.cedar.ac.uk/resource/6095/Limits/Exclusion_per_Grid_ROOTFiles/Multijet_SM_GG_onestepCC_EE60_limits.root|OBS/EXP]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-04/fig_12.png|Fig. 12]] | [[http://hepdata.cedar.ac.uk/resource/6095/Limits/Exclusion_per_Grid_ROOTFiles/Multijet_SMGG2WWZZ_limits.root|OBS/EXP]] <<BR>> ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-05/|SUSY_2013_05]] ||[[SmsDictionary#T2bb|T2bb]] <<BR>> [[SmsDictionary#T6bbWWoff|T6bbWWonC150]] <<BR>> [[SmsDictionary#T6bbWWoff|T6bbWWoffD005]] <<BR>> [[SmsDictionary#T6bbWWoff|T6bbWWoffD020]] <<BR>> [[SmsDictionary#T6bbWW|T6bbWWonM1300]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-05/figaux_04.png|Fig.(aux) 4]] | [[http://hepdata.cedar.ac.uk/view/ins1247462/d32|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-05/fig_06b.png|Fig. 6b]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-05/figaux_08a.png|Fig.(aux) 8a]] | [[http://hepdata.cedar.ac.uk/view/ins1247462/d37|YES]]  <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-05/figaux_08b.png|Fig.(aux) 8b]] | [[http://hepdata.cedar.ac.uk/view/ins1247462/d38|YES]] <<BR>>  [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-05/figaux_09.png|Fig.(aux) 9]] | [[http://hepdata.cedar.ac.uk/view/ins1247462/d39|YES]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-05/fig_05.png|Fig. 5]] | [[http://hepdata.cedar.ac.uk/view/ins1247462/d1|EXP]][[http://hepdata.cedar.ac.uk/view/ins1247462/d2|+]][[http://hepdata.cedar.ac.uk/view/ins1247462/d3|-]] | [[http://hepdata.cedar.ac.uk/view/ins1247462/d4|OBS]][[http://hepdata.cedar.ac.uk/view/ins1247462/d5|+]][[http://hepdata.cedar.ac.uk/view/ins1247462/d6|-]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-05/fig_06b.png|Fig. 6b]] | [[http://hepdata.cedar.ac.uk/view/ins1247462/d13|EXP]][[http://hepdata.cedar.ac.uk/view/ins1247462/d14|+]][[http://hepdata.cedar.ac.uk/view/ins1247462/d15|-]] | [[http://hepdata.cedar.ac.uk/view/ins1247462/d16|OBS]][[http://hepdata.cedar.ac.uk/view/ins1247462/d17|+]][[http://hepdata.cedar.ac.uk/view/ins1247462/d18|-]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-05/fig_06c.png|Fig. 6c]] | [[http://hepdata.cedar.ac.uk/view/ins1247462/d19|EXP]][[http://hepdata.cedar.ac.uk/view/ins1247462/d20|+]][[http://hepdata.cedar.ac.uk/view/ins1247462/d21|-]] | [[http://hepdata.cedar.ac.uk/view/ins1247462/d22|OBS]][[http://hepdata.cedar.ac.uk/view/ins1247462/d23|+]][[http://hepdata.cedar.ac.uk/view/ins1247462/d24|-]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-05/fig_06d.png|Fig. 6d]] | [[http://hepdata.cedar.ac.uk/view/ins1247462/d25|EXP]][[http://hepdata.cedar.ac.uk/view/ins1247462/d26|+]][[http://hepdata.cedar.ac.uk/view/ins1247462/d27|-]] | [[http://hepdata.cedar.ac.uk/view/ins1247462/d28|OBS]][[http://hepdata.cedar.ac.uk/view/ins1247462/d29|+]][[http://hepdata.cedar.ac.uk/view/ins1247462/d30|-]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-05/fig_06a.png|Fig. 6a]] | [[http://hepdata.cedar.ac.uk/view/ins1247462/d7|EXP]][[http://hepdata.cedar.ac.uk/view/ins1247462/d8|+]][[http://hepdata.cedar.ac.uk/view/ins1247462/d9|-]] | [[http://hepdata.cedar.ac.uk/view/ins1247462/d10|OBS]][[http://hepdata.cedar.ac.uk/view/ins1247462/d11|+]][[http://hepdata.cedar.ac.uk/view/ins1247462/d12|-]] ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-08/|SUSY_2013_08]] ||[[smsDictionary#T6ttZZ|T6ttZZD180]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-08/figaux_06.png|Fig.(aux) 6]] [[http://hepdata.cedar.ac.uk/view/ins1286622/d33|YES]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-08/fig_04.png|Fig. 4]] | [[http://hepdata.cedar.ac.uk/view/ins1286622/d8|EXP]][[http://hepdata.cedar.ac.uk/view/ins1286622/d9|+]][[http://hepdata.cedar.ac.uk/view/ins1286622/d10|-]] | [[http://hepdata.cedar.ac.uk/view/ins1286622/d11|OBS]][[http://hepdata.cedar.ac.uk/view/ins1286622/d12|+]][[http://hepdata.cedar.ac.uk/view/ins1286622/d13|-]] ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/|SUSY_2013_09]] ||[[SmsDictionary#T1tttt|T1tttt]] <<BR>> [[SmsDictionary#T5tctc|T5tctcD020]] <<BR>> [[SmsDictionary#T5WW|T5WWx200]] <<BR>> [[SmsDictionary#T6ttWW|T6ttWWLSP060]]  <<BR>> [[SmsDictionary#T6ttWW|T6ttWWx200]] <<BR>> T8ChiSlep050050 <<BR>> T7ChiSlep050050 <<BR>> T8WWZZ050050 <<BR>> T7WWZZ050050 <<BR>> T7btbtWWM3118LSP060 ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/figaux_11a.png|Fig.(aux) 11a]] | [[http://hepdata.cedar.ac.uk/view/ins1289225/d39|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/figaux_11c.png|Fig.(aux) 11c]] | [[http://hepdata.cedar.ac.uk/view/ins1289225/d40|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/figaux_12a.png|Fig.(aux) 12a]] | [[http://hepdata.cedar.ac.uk/view/ins1289225/d38|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/figaux_13a.png|Fig.(aux) 13a]] | [[http://hepdata.cedar.ac.uk/view/ins1289225/d41|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/figaux_13b.png|Fig.(aux) 13b]] | [[http://hepdata.cedar.ac.uk/view/ins1289225/d43|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/figaux_12e.png|Fig.(aux) 12e]] | [[http://hepdata.cedar.ac.uk/view/ins1289225/d44|YES]] <<BR>>  [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/figaux_12d.png|Fig.(aux) 12d]] | [[http://hepdata.cedar.ac.uk/view/ins1289225/d37|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/figaux_12c.png|Fig.(aux) 12c]] | [[http://hepdata.cedar.ac.uk/view/ins1289225/d36|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/figaux_12b.png|Fig.(aux) 12b]] | [[http://hepdata.cedar.ac.uk/view/ins1289225/d45|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/figaux_11b.png|Fig.(aux) 11b]] | [[http://hepdata.cedar.ac.uk/view/ins1289225/d46|YES]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/fig_05a.png|Fig. 5a]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/fig_05c.png|Fig. 5c]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/fig_06a.png|Fig. 6a]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/fig_07a.png|Fig. 7a]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/fig_07b.png|Fig. 7b]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/fig_06e.png|Fig. 6e]] | NO <<BR>>  [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/fig_06d.png|Fig. 6d]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/fig_06c.png|Fig. 6c]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/fig_06b.png|Fig. 6b]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/fig_05b.png|Fig. 5b]] | NO ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-11/|SUSY_2013_11]] ||[[SmsDictionary#TChiWW|TChiWW]] <<BR>> [[SmsDictionary#TChipChimSlepSnu|TChipChimSlepSnu050]]  <<BR>>  [[SmsDictionary#TChiWZ|TChiWZ]] <<BR>> [[SmsDictionary#TSlepSlep|TSlepSlep]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-11/figaux_18.png|Fig.(aux) 18]] |  [[http://hepdata.cedar.ac.uk/view/ins1286761/d62|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-11/figaux_19a.png|Fig.(aux) 19a]] |  [[http://hepdata.cedar.ac.uk/view/ins1286761/d63|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-11/figaux_19b.png|Fig.(aux) 19b]] |  [[http://hepdata.cedar.ac.uk/view/ins1286761/d64|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-11/figaux_20c.png|Fig.(aux) 20c]] |  [[http://hepdata.cedar.ac.uk/view/ins1286761/d67|YES]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-11/fig_06a.png|Fig. 6a]] | [[http://hepdata.cedar.ac.uk/view/ins1286761/d14|OBS]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-11/fig_05.png|Fig. 5]] | [[http://hepdata.cedar.ac.uk/view/ins1286761/d12|OBS]] | [[http://hepdata.cedar.ac.uk/view/ins1286761/d13|EXP]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-11/fig_07a.png|Fig. 7a]] | [[http://hepdata.cedar.ac.uk/view/ins1286761/d17|OBS]] | [[http://hepdata.cedar.ac.uk/view/ins1286761/d18|EXP]]  <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-11/fig_08c.png|Fig. 8c]] | [[http://hepdata.cedar.ac.uk/view/ins1286761/d25|OBS]] | [[http://hepdata.cedar.ac.uk/view/ins1286761/d26|EXP]] ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-12/|SUSY-2013-12]] ||[[SmsDictionary#TChiChipmHW|TChiChipmHW]] <<BR>> [[SmsDictionary#TChiWZoff|TChiWZoff]] <<BR>> [[SmsDictionary#TChiChipmSlepL|TChiChipmSlepL050]] <<BR>> [[SmsDictionary#TChiChipmStauL|TChiChipmStauL050]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-12/figaux_01d.png|Fig.(aux) 1d]] | [[http://hepdata.cedar.ac.uk/view/ins1282905/d36|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-12/figaux_01b.png|Fig.(aux) 1b]] | [[http://hepdata.cedar.ac.uk/view/ins1282905/d37|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-12/figaux_01a.png|Fig.(aux) 1a]] | [[http://hepdata.cedar.ac.uk/view/ins1282905/d36|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-12/figaux_01c.png|Fig.(aux) 1c]] | [[http://hepdata.cedar.ac.uk/view/ins1282905/d38|YES]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-12/fig_07d.png|Fig7d]] | [[http://hepdata.cedar.ac.uk/view/ins1282905/d24|OBS]] | [[http://hepdata.cedar.ac.uk/view/ins1282905/d25|EXP]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-12/fig_07b.png|Fig7b]] | [[http://hepdata.cedar.ac.uk/view/ins1282905/d20|OBS]] | [[http://hepdata.cedar.ac.uk/view/ins1282905/d21|EXP]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-12/fig_07a.png|Fig7a]] | [[http://hepdata.cedar.ac.uk/view/ins1282905/d18|OBS]] | [[http://hepdata.cedar.ac.uk/view/ins1282905/d19|EXP]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-12/fig_07c.png|Fig7c]] | [[http://hepdata.cedar.ac.uk/view/ins1282905/d22|OBS]] | [[http://hepdata.cedar.ac.uk/view/ins1282905/d23|EXP]] ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-14/|SUSY_2013_14]] ||TStauStau (like TSlepSlep?) <<BR>> [[SmsDictionary#TChiChipmStauStau|TChiChipmStauStau050]] <<BR>> [[SmsDictionary#TChipChimStauSnu|TChipChimStauSnu050]] ||no Limit Histo <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-14/figaux_11b.png|Fig.(aux) 11b]] | [[http://hepdata.cedar.ac.uk/view/ins1304288/d29|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-14/figaux_11a.png|Fig.(aux) 11a]] | [[http://hepdata.cedar.ac.uk/view/ins1304288/d28|YES]] ||no excl. line <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-14/figaux_11b.png|Fig.(aux) 11b]] | NO <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-14/fig_07b.png|Fig. 7b]] | [[http://hepdata.cedar.ac.uk/view/ins1304288/d20|OBS]] | [[http://hepdata.cedar.ac.uk/view/ins1304288/d19|EXP]] ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/|SUSY_2013_15]] ||[[SmsDictionary#T2tt|T2tt]] <<BR>> [[SmsDictionary#T2bbWW|T2bbWW]] <<BR>> T2bbWWoff <<BR>> [[SmsDictionary#T6bbWW|T6bbWWoffx200]] <<BR>> [[SmsDictionary#T6bbWW|T6bbWWoffC150]] <<BR>> [[SmsDictionary#T6bbWW|T6bbWWoffC106]] <<BR>> [[SmsDictionary#T6bbWW|T6bbWWoffD005]] <<BR>> [[SmsDictionary#T6bbWW|T6bbWWoffD020]] <<BR>> [[SmsDictionary#T6bbWW|T6bbWWoffD010]] <<BR>> [[SmsDictionary#T6bbWW|T6bbWWoffM1300]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/figaux_013.png|Fig.(aux) 13]] | [[http://hepdata.cedar.ac.uk/view/ins1304456/d1|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/figaux_014.png|Fig.(aux) 14]] | [[http://hepdata.cedar.ac.uk/view/ins1304456/d4|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/figaux_015.png|Fig.(aux) 15]] | [[http://hepdata.cedar.ac.uk/view/ins1304456/d7|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/figaux_016.png|Fig.(aux) 16]] | [[http://hepdata.cedar.ac.uk/view/ins1304456/d10|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/figaux_017.png|Fig.(aux) 17]] | [[http://hepdata.cedar.ac.uk/view/ins1304456/d13|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/figaux_018.png|Fig.(aux) 18]] | [[http://hepdata.cedar.ac.uk/view/ins1304456/d16|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/figaux_019.png|Fig.(aux) 19]] | [[http://hepdata.cedar.ac.uk/view/ins1304456/d19|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/figaux_020.png|Fig.(aux) 20]] | [[http://hepdata.cedar.ac.uk/view/ins1304456/d22|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/figaux_021.png|Fig.(aux) 21]] | [[http://hepdata.cedar.ac.uk/view/ins1304456/d25|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/figaux_022.png|Fig.(aux) 22]] | [[http://hepdata.cedar.ac.uk/view/ins1304456/d28|YES]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/fig_015.png|Fig. 15]] | [[http://hepdata.cedar.ac.uk/view/ins1304456/d2|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/fig_015.png|Fig. 15]] | [[http://hepdata.cedar.ac.uk/view/ins1304456/d2|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/fig_015.png|Fig. 15]] | [[http://hepdata.cedar.ac.uk/view/ins1304456/d2|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/fig016.png|Fig. 16]] | [[http://hepdata.cedar.ac.uk/view/ins1304456/d11|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/fig_017.png|Fig. 17]] | [[http://hepdata.cedar.ac.uk/view/ins1304456/d14|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/fig_018.png|Fig. 18]] | [[http://hepdata.cedar.ac.uk/view/ins1304456/d17|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/fig_019.png|Fig. 19]] | [[http://hepdata.cedar.ac.uk/view/ins1304456/d20|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/fig_020.png|Fig. 20]] | [[http://hepdata.cedar.ac.uk/view/ins1304456/d23|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/fig_021.png|Fig. 21]] | [[http://hepdata.cedar.ac.uk/view/ins1304456/d26|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/fig_022.png|Fig. 22]] | [[http://hepdata.cedar.ac.uk/view/ins1304456/d29|YES]] ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-19/|SUSY_2013_19]] ||[[SmsDictionary#T2tt|T2tt DF(?)]] <<BR>> [[SmsDictionary#T2tt|T2tt SF(?)]] <<BR>> [[SmsDictionary#T2bbWW|T2bbWW]] <<BR>> [[SmsDictionary#T6bbWW|T6bbWWC106]] <<BR>> [[SmsDictionary#T6bbWW|T6bbWWx200]] <<BR>> [[SmsDictionary#T6bbWW|T6bbWWD10 (off?)]] <<BR>> [[SmsDictionary#T6bbWW|T6bbWWLSP001]] <<BR>> [[SmsDictionary#T6bbWW|T6bbWWM1300]] ||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-19/figaux_10a.png|Fig.(aux) 10a]] | [[http://hepdata.cedar.ac.uk/view/ins1286444/d72|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-19/figaux_10b.png|Fig.(aux) 10b]] | [[http://hepdata.cedar.ac.uk/view/ins1286444/d73|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-19/figaux_03e.png|Fig.(aux) 3e]] | [[http://hepdata.cedar.ac.uk/view/ins1286444/d42|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-19/figaux_03f.png|Fig.(aux) 3f]] | [[http://hepdata.cedar.ac.uk/view/ins1286444/d68|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-19/figaux_03d.png|Fig.(aux) 3d]] | [[http://hepdata.cedar.ac.uk/view/ins1286444/d39|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-19/figaux_03b.png|Fig.(aux) 3b]] | [[http://hepdata.cedar.ac.uk/view/ins1286444/d33|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-19/figaux_03a.png|Fig.(aux) 3a]] | [[http://hepdata.cedar.ac.uk/view/ins1286444/d30|YES]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-19/figaux_03c.png|Fig.(aux) 3c]] | [[http://hepdata.cedar.ac.uk/view/ins1286444/d36|YES]] ||excl-line for SF+DF (?) data next line <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-19/fig_18.png|Fig. 18]] | [[http://hepdata.cedar.ac.uk/view/ins1286444/d19|OBS]][[http://hepdata.cedar.ac.uk/view/ins1286444/d21|-]] | [[http://hepdata.cedar.ac.uk/view/ins1286444/d20|EXP]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-19/fig_19.png|Fig. 19]] | [[http://hepdata.cedar.ac.uk/view/ins1286444/d22|OBS]][[http://hepdata.cedar.ac.uk/view/ins1286444/d24|-]] | [[http://hepdata.cedar.ac.uk/view/ins1286444/d20|EXP]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-19/fig_20.png|Fig. 20]] | [[http://hepdata.cedar.ac.uk/view/ins1286444/d25|OBS]][[http://hepdata.cedar.ac.uk/view/ins1286444/d27|-]] | [[http://hepdata.cedar.ac.uk/view/ins1286444/d26|EXP]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-19/fig_17.png|Fig. 17]] | [[http://hepdata.cedar.ac.uk/view/ins1286444/d16|OBS]][[http://hepdata.cedar.ac.uk/view/ins1286444/d18|-]] | [[http://hepdata.cedar.ac.uk/view/ins1286444/d17|EXP]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-19/fig_15.png|Fig. 15]] | [[http://hepdata.cedar.ac.uk/view/ins1286444/d10|OBS]][[http://hepdata.cedar.ac.uk/view/ins1286444/d12|-]] | [[http://hepdata.cedar.ac.uk/view/ins1286444/d11|EXP]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-19/fig_14.png|Fig. 14]] | [[http://hepdata.cedar.ac.uk/view/ins1286444/d7|OBS]][[http://hepdata.cedar.ac.uk/view/ins1286444/d9|-]] | [[http://hepdata.cedar.ac.uk/view/ins1286444/d8|EXP]] <<BR>> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-19/fig_16.png|Fig. 16]] | [[http://hepdata.cedar.ac.uk/view/ins1286444/d13|OBS]][[http://hepdata.cedar.ac.uk/view/ins1286444/d15|-]] | [[http://hepdata.cedar.ac.uk/view/ins1286444/d14|EXP]] ||


----
ATLAS_CONF_2012_105:

 * ss : 8 OK
 * lumi: 5.
 * pas: ATLAS-CONF-2012-105 OK
 * arxiv: not available -> use CDS entry instead?
 * URL: OK
 * axes: OK
 * checked: OK
 * lastUpdate: 2014/09/16 -> added to info.txt
 * publisheddata: False --> added to info.txt
 * orig:<<BR>>no digital data for limitHisto available, but there is a T1ttt.txt file with limitHisto infos in the orig. Where they are from? <<BR>> no digital data for Exclusionline available (exclusionline in sms.root pruduced by our one, not reproducible

----
ATLAS_CONF_2012_166:

 * ss : 8.00 TeV OK
 * lumi: 13.00 fb-1 OK
 * pas: ATLAS-CONF-2012-166 OK
 * arxiv: not available -> use CDS entry instead?
 * URL: OK
 * axes: OK
 * checked: OK
 * lastUpdate: 2014/09/16 -> added to info.txt
 * superseded_by: ATLAS_2013_037 ok
 * publisheddata: False --> added to info.txt
 * orig:<<BR>>no digital data for limitHisto or ExclusionLines available (Data for limitHisto in orig, where are they from?)

----
ATLAS_CONF_2013_001:

 * ss : 8.00 TeV OK
 * lumi: 12.80 fb-1 OK
 * pas: ATLAS-CONF-2013-001 OK
 * URL: OK
 * axes: OK
 * checked: OK
 * lastUpdate: 2014/09/16 -> added to info.txt
 * superseded_by: SUSY_2013_005 ok
 * publisheddata: False --> added to info.txt
 * orig:<<BR>>no digital data for limitHisto or ExclusionLines available, There is something wirred with the datafiles in orig, official data needed for cross-checking

----
ATLAS_CONF_2013_007:

 * ss : 8.00 TeV OK
 * lumi: 20.70 fb-1 OK
 * pas: ATLAS-CONF-2013-007 OK
 * URL: OK
 * axes: OK
 * checked: OK
 * lastUpdate: 2014/09/21 -> added to info.txt
 * publisheddata: False --> added to info.txt
 * comment: ... added to info.txt (found on conf-note)
 * orig:<<BR>>no digital data for limitHisto or ExclusionLines available, (data in orig, where they are from?)

----
ATLAS_CONF_2013_024:

 * ss : 8.00 TeV OK
 * lumi: 21 fb-1 OK
 * pas: ATLAS-CONF-2013-024 OK
 * URL: OK
 * axes: OK
 * checked: OK
 * lastUpdate: 2014/09/21 -> added to info.txt
 * publisheddata: False --> added to info.txt
 * orig:<<BR>>no digital data for limitHisto or ExclusionLines available, (data in orig, where they are from?)

----
ATLAS_CONF_2013_025:

 * ss : 8.00 TeV OK
 * lumi: 20.7 fb-1 OK
 * pas: ATLAS-CONF-2013-025 OK
 * URL: OK
 * axes: OK
 * checked: OK
 * lastUpdate: 2014/09/21 -> added to info.txt
 * publisheddata: False --> added to info.txt
 * orig:<<BR>>no digital data for limitHisto or ExclusionLines available, (data in orig, where they are from?)

----
ATLAS_CONF_2013_028:

 * ss : 8.00 TeV OK
 * lumi: 20.7 fb-1 OK
 * pas: ATLAS-CONF-2013-028 OK
 * URL: OK
 * axes: OK
 * checked: OK
 * lastUpdate: 2014/09/22 -> added to info.txt
 * publisheddata: False --> added to info.txt
 * orig:<<BR>>no digital data for limitHisto or ExclusionLines available, (data in orig, where they are from?)

----
ATLAS_CONF_2013_035:

 * ss : 8.00 TeV OK
 * lumi: 20.7 fb-1 OK
 * pas: ATLAS-CONF-2013-035 OK
 * URL: OK
 * axes: OK
 * checked: OK
 * lastUpdate: 2014/09/22 -> added to info.txt
 * publisheddata: True --> added to info.txt
 * orig:<<BR>> digital data for limitHisto available, (no published data for exclusionLines)

----
ATLAS_CONF_2013_036:

 * ss : 8.00 TeV OK
 * lumi: 20.7 fb-1 OK
 * pas: ATLAS-CONF-2013-036 OK
 * URL: OK
 * axes: OK
 * checked: OK
 * lastUpdate: 2014/09/22 -> added to info.txt
 * publisheddata: True --> added to info.txt
 * orig:<<BR>> digital data for limitHisto available, (no published data for exclusionLines)

----
ATLAS_CONF_2013_037:

 * ss : 8 TeV OK
 * lumi: 20.7 fb-1 OK
 * pas: ATLAS-CONF-2013-037 OK
 * arxiv: not available -> use CDS entry instead?
 * contact: OK
 * URL: OK
 * axes: OK
 * checked: OK
 * lastUpdate: 2014/09/16 -> added to info.txt
 * supersedes: -> ATLAS_CONF_2013_037 added to info.txt
 * publisheddata: False --> added to info.txt
 * orig:<<BR>>no digital data for limitHisto or ExclusionLines available (Data for limitHisto and exclusionLine in orig, where are they from?)

----
ATLAS_CONF_2013_047:

 * ss : 8 OK
 * lumi: 20.3 OK
 * pas: ATLAS-CONF-2013-047 OK
 * URL: OK added CDS entry
 * published data: True (is this OK when we derived the masses on the y-axis?)
 * axes: OK
 * orig:<<BR>>no exclusionlines available (but in database for TGQ, T2, T5WW -> where from?)<<BR>>all upper limit maps online and in database (but for T6WWLSP060 and T5WWLSP060 we changed the y-axis from x-value to M2) -> added comment to info.txt
 * constraints: T5tctc is constraint to t plus jet but jet includes more then just c, right?
 * comment: T5WWLSP060 and T6WWLSP060 originally have xvalue on y-axes, changed by us to M2 -> added to info.txt
 * checked: OK
 * lastUpdate: 2014/09/16 -> added to info.txt
 * prettyname: OK

----
ATLAS_CONF_2013_048:

 * ss : 8 OK
 * lumi: 20.3 OK
 * pas: ATLAS-CONF-2013-048 OK
 * URL: OK added CDS entry
 * published data: True
 * axes: OK
 * orig:<<BR>>no exclusionlines available <<BR>> limit histos are online
 * comment: T6bbWWM1300 can also be found in ATLAS-CONF-2013-065 as combination -> added to info.txt
 * checked: OK
 * lastUpdate: 2014/09/16 -> added to info.txt
 * prettyname: OK

----
ATLAS_CONF_2013_049:

 * ss : 8 OK
 * lumi: 20.3 OK
 * pas: ATLAS-CONF-2013-049 OK
 * URL: OK added CDS entry
 * published data: True
 * axes: entries for TSlepSlepR and TSlepSlepL but no dictionaries although data is available
 * condition: no contion for TChipChimSlepSnu, TSlepSlepL, TSlepSlepR
 * fuzzycondition: no fuzzycondition for TChipChimSlepSnu, TSlepSlepL, TSlepSlepR
 * constrains: no constrains for TChipChimSlepSnu, TSlepSlepL, TSlepSlepR
 * orig:<<BR>> no exclusionline for TChipChimSlepSnu <<BR>> exclusionline for TSlepSlep but not online (where from?)  <<BR>> limit histos are online (TChipChimSlepSnu was set to fb though it's pb -> fixed this)
 * checked: only TSlepSlep is checked
 * lastUpdate: 2014/09/16 -> added to info.txt
 * prettyname: OK
 * what's with the Chi to W model? There are upper limit maps in the paper.

----
ATLAS_CONF_2013_053:

 * ss : 8 OK
 * lumi: 20.3 OK
 * pas: ATLAS-CONF-2013-053 OK
 * URL: OK added CDS entry
 * published data: True -> set to False
 * axes: OK
 * orig:<<BR>> nothing online, where are the limits for T2bb from?
 * comment: ATLAS recommends not to use this -> added to info.txt
 * checked: only TSlepSlep is checked
 * lastUpdate: 2014/09/16 -> added to info.txt
 * superseded_by: SUSY-2013-05-> added to info.txt
 * prettyname: OK

----
ATLAS_CONF_2013_061:

 * ss: 8 OK -> added units
 * lumi: 20.1 OK -> added units
 * pas: ATLAS-CONF-2013-061 OK
 * URL: OK added CDS entry
 * published data: True -> set to False
 * axes: OK
 * orig: <<BR>> upper limits online <<BR>> no exclusionlines available
 * checked: OK
 * lastUpdate: 2014/09/17 -> added to info.txt
 * prettyname: OK

----
ATLAS_CONF_2013_062:

 * ss: OK
 * lumi: OK
 * pas: ATLAS-CONF-2013-062 OK
 * URL: OK added CDS entry
 * published data: True
 * axes: OK
 * orig: <<BR>> upper limits online <<BR>> no exclusionlines available
 * comment: "T5WWLSP060 and T6WWLSP060 originally have xvalue on y-axes, changed by us to M2" -> added to info.txt
 * checked: OK
 * lastUpdate: 2014/09/18 -> added to info.txt
 * prettyname: OK
 * why is T6bbWW offshell? Because CONF-note says: "mass difference between the lighter chargino and the LSP is 5 GeV (top) or 20 GeV (bottom)" means: M(Chargino)-M(LSP) < M(W)?

----
ATLAS_CONF_2013_065:

 * ss: OK
 * lumi: OK
 * pas: ATLAS-CONF-2013-065 OK
 * URL: OK added CDS entry
 * published data: True
 * axes: OK
 * orig: <<BR>> upper limits online <<BR>> no exclusionlines available
 * comment: "T6bbWWM1300 combines the T6bbWW result from ATLAS-CONF-2013-065 and from ATLAS-CONF-2013-048" -> added to info.txt
 * checked: OK
 * lastUpdate: 2014/09/18 -> added to info.txt
 * prettyname: OK
 * what's with the T2tt same flavor resp. why do we use the opposite flavor as T2tt? in the CONF-note the present only the combination of OF and SF

----
ATLAS_CONF_2013_068:

 * ss: 8 OK
 * lumi: 20.3 OK
 * pas: ATLAS-CONF-2013-068 OK
 * URL: OK added CDS entry
 * published data: False
 * axes: no
 * orig: empty
 * checked: not yet assigned
 * lastUpdate: 2014/09/18 -> added to info.txt
 * prettyname: OK
 * not sure if this topology is really T2cc
 * there are no upper limits available, we only have the info.txt to remind us?

----
ATLAS_CONF_2013_089:

 * ss: 8 OK
 * lumi: 20.3 OK
 * pas: ATLAS-CONF-2013-089 OK
 * URL: OK added CDS entry
 * published data: True
 * axes: OK
 * orig: <<BR>> upper limits online <<BR>> no exclusionlines available
 * checked: OK
 * comment: T5WWLSP060 and T6WWLSP060 originally have xvalue on y-axes, changed by us to M2 - there are more topologies (with more then three masses)
 * lastUpdate: 2014/09/18 -> added to info.txt
 * prettyname: OK

----
ATLAS_CONF_2013_093:

 * ss: 8 OK
 * lumi: 20.3 OK
 * pas: ATLAS-CONF-2013-093 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: OK
 * publishedData: True OK
 * axes: OK
 * orig:
  . exclusion_TChiChipmHW > fig_08 slight changes in EL ?''-> contour not online, where is the line from? (VM)<<BR>>''
  . TChiChipmHW.data from /orig is up to date

----
SUSY_2013_04:

 * ss: 8 OK
 * lumi: 20.3 OK
 * pas: SUSY-2013-04 OK
 * arxiv: OK
 * publication: OK
 * URL: Ok
 * publishedData: NA -> changed to False in info.txt
 * axes: OK ''-> added T5tttt and T5WW (and T5WWLSP060 remove the # when there are upper limits) also constraint, condition, fuzzycondition, category (VM) ''
 * orig:
  . orig: T1tttt.txt (Aux Fig 11a) was digitized by Suchi. the plot is on twiki, but cannot find official data
  . several .root files available for exclusion lines on twiki
  . '' -> not on the twiki but on HepData, copied root files to /orig, linked the names via names.txt and added the lines to sms.root   (VM)''
  . ''-> on twiki there are upper limits for T5WW050 too, but one has to digitize them by hand'' ''(VM)''
  .
 * ''comment: there are exclusion lines for T5WWLSP060 and T7WZWZ050050 also -> added to info.txt (VM)''
 * checked: OK
 * lastUpdate: 2014/09/23 -> added to info.txt

----
SUSY_2013_05:

 * ss: 8 OK
 * lumi: 20.1 OK
 * pas: SUSY-2013-05 OK
 * arxiv: OK
 * publication: OK
 * URL: OK
 * publishedData: NA -> added False in info.txt
 * axes: ? unsure if order has to be changed
 * orig:
  . T2bb.dat > Table 32 (Auxiliary Figure 4.) official data changed
  . T6bbWWM1300.dat > Table 39 (Auxiliary Figure 9.) official data changed
  . T6bbWWoffD005.dat > Table 37 (Auxiliary Figure 8A.) official data changed
  . T6bbWWD005_exc.dat > is probably Figure 6, but not sure which table since data has changed
  . T6bbWWD020_exc.dat > this graph looks very weird, cannot find match, but pobably one of Figures 6
  . T6bbWWoffD020.dat > Table 38 (Auxiliary Figure 8B.) official data changed
 * checked: OK
 * lastUpdate: 2014/09/18 ->added to info.txt

 * '' all exclusion lines and all upper limits (except T6bbWWC150) are online on hepData! See names.txt to find the related figures and tables on hepData and on ATLAS twiki -> updated orig, sms.root and sms.py (VM)''

 * ''axes: OK (VM)''
 * ''publisheddata: True -> changed in info.txt (VM)''
 * ''comment: upper limits for T6bbWWC150 are not public -> added to info.txt (VM)''
 * ''supersedes: ATLAS_CONF_2013_001 -> added to info.txt (VM)''
 * '' lastUpdate: 2014/09/22 -> changed in info.txt (VM)''
 * ''exclusion lines need to be cut to avoid fluctuations (VM)''

----
SUSY_2013_08:

 * ss: 8
 * lumi: 20.3 OK
 * pas: SUSY-2013-08
 * arxiv: NA -> added http://arxiv.org/abs/1403.5222 to info.txt
 * publication: NA -> added http://link.springer.com/article/10.1140/epjc/s10052-014-2883-6 to info.txt
 * URL: OK
 * publishedData: NA -> added True in info.txt
 * axes: OK
 * orig:
  . T6ttZZ:  plot looks changed, but data is the same
  . exclusion_T6ttZZ.txt > Table 11 (Figure 4.) data OK
  . exclusionm1_T6ttZZ.txt > Table 13 (Figure 4.) data OK
  . exclusionp1_T6ttZZ.txt > Table 12 (Figure 4.) data OK
  . expectedexclusionm1_T6ttZZ.txt > Table 10 (Figure 4.) data OK
  . expectedexclusionp1_T6ttZZ.txt > Table 9 (Figure 4.) data OK
  . expectedexclusion_T6ttZZ.txt > Table 8 (Figure 4.) data OK

----
SUSY_2013_09:

 * ss: 8 OK
 * lumi: 20.3 OK
 * pas: SUSY-2013-09 OK
 * arxiv: NA -> added http://arxiv.org/abs/1404.2500 to convert.py
 * publication: NA -> added http://link.springer.com/article/10.1007/JHEP06(2014)035 to convert.py
 * URL: OK
 * publishedData: NA -> added True to convert.py
 * axes: OK
 * orig:
  . T1tttt > Table 39 (Fig 5a) OK
  . T5tctc > Table 40 (Fig 5c) OK
  . T5WW > Table 38 (Fig 6a) OK
  . T6ttWW050 > Table 43 (Fig 7b) OK
  . T6ttWWLSP060 > Table 41 (Fig 7a) OK
  . T7btbtWWLSP060 > Table 46 (Fig 5b) OK
  . T7WWZZ > Table 45 (Fig 6b) OK
  . T8WWZZ > Table 36 (Fig 6c) OK
  . some additional tables are available on twiki
 * checked: not assigned
 * lastUpdate: 2014/09/19 ->added to info.txt

----
SUSY_2013_11:

 * ss: 8 OK
 * lumi: 20.3 OK
 * pas: SUSY-2013-11 OK
 * arxiv: NA -> added http://arxiv.org/abs/1403.5294 to convert.py
 * publication: NA -> added http://link.springer.com/article/10.1007/JHEP05(2014)071 to convert.py
 * URL: OK
 * publishedData: NA -> added False to convert.py
 * axes: OK
 * orig:
  . TChipChimSlepsnu > Table 63 (Fig 19a) additional datapoints on twiki
  . TChiWW > Table 62 (Fig 18) data OK
  . TChiWZ > Table 64 (Fig 19b) data OK
  . TSlepSlep > seperate tables for lL, lR, and lLR. if one of these tables has been used, data has changed on twiki
 * checked: no entry
 * lastUpdate: 2014/09/19 ->added to convert.py

----
SUSY_2013_12:

 * ss: 8 OK
 * lumi: 20.3 OK
 * pas: SUSY-2013-12 OK
 * arxiv: NA -> added http://arxiv.org/abs/1402.7029 to convert.py
 * publication: NA -> added http://link.springer.com/article/10.1007/JHEP04(2014)169 to convert.py
 * URL: OK
 * publishedData: NA -> added True in convert.py
 * axes: OK
 * orig:
  . TChiChipmSlepL > Table 36 (aux. fig. 1A) data OK
  . TChiChipmStauL > Table 38 (aux. fig. 1C) data OK
  . TChiWh > Table 39 (aux. fig. 1D) data OK
  . TChiWZ > Table 37 (aux. fig. 1B) data OK
  . exc_slepL_expected > Table 19 (fig 7A) data OK
  . exc_slepL_obs > Table 18 (fig 7A) data OK
  . exc_stauL_expected > Table 23 (fig 7C) data OK
  . exc_stauL_obs > Table 22 (fig 7C) data OK
  . exc_tchiwh_expected > Table 25 (fig 7D) data OK
  . exc_tchiwh_obs > Table 24 (fig 7D) data OK
  . exc_tchiwz_expected > Table 21 (fig 7B) data OK
  . exc_tchiwz_obs > Table 20 (fig 7B) data OK
  . -> added names.txt
 * checked: no entry
 * lastUpdate: -> added 2014/09/23 to convert.py

----
SUSY_2013_14:

 * ss: 8 OK
 * lumi: 20.3 OK
 * pas: SUSY-2013-14 OK
 * arxiv: NA ->  http://arxiv.org/abs/1407.0350 on twiki
 * publication: NA -> accepted by JHEP
 * URL: OK
 * publishedData: NA
 * axes: OK
 * orig:
  . no data in /orig, but on twiki

----
SUSY_2013_15:

 * ss: 8 OK
 * lumi: 20.3 OK
 * pas: ATLAS-SUSY-2013-15
 * arxiv: NA ->  http://arxiv.org/abs/1407.0583 on twiki
 * publication: NA -> submitted to JHEP
 * URL: OK
 * publishedData: NA
 * axes: no entry
 * orig:
  . no data in /orig, no data on twiki

----
SUSY_2013_19:

 * ss: 8 OK
 * lumi: 20.3 OK
 * pas: ATLAS-SUSY-2013-19 OK
 * arxiv: NA -> added http://arxiv.org/abs/1403.4853 to convert.py
 * publication: NA -> added http://link.springer.com/article/10.1007/JHEP06(2014)124 to convert.py
 * URL: OK
 * publishedData: NA
 * axes: OK
 * orig:
  . T2bbWW > Table 42 (aux fig 3e) data OK
  . T2tt > Table 72 (aux fig 10a) data OK
  . T6bbWWC106 > Table 68 (aux fig 3f) data OK
  . T6bbWWD010 > Table 33 (aux fig 3b) neg values?, rest OK
  . T6bbWWLSP001 > Table 30 (aux fig 3a) data OK
  . T6bbWWM1300 > Table 36 (aux fig 3c) data OK
  . T6bbWWx200 > Table 39 (aux fig 3d) data OK
 * checked: no entry
 * lastUpdate: 2014/09/23

 . __ __ please check the constraints! something is really not ok there:
 . [[[jet],[W+]],[[jet],[W-]]] is T6WW, right?
 . PrivateListOfAnalyses states T6bbWW

----
__ __

== 8TEV ==
----------
__ SUS12017: __

 * ss : 8 OK
 * lumi: 10.5 OK
 * pas: SUS-12-017 OK
 * arxiv: OK
 * publication: OK
 * URL: WRONG -> corrected in convert.py
 * publishedData: NA
 * axes: OK
 * orig:   . two histograms in in sms.root, more available on PhysicsResultsSUS
  . same for exclusion lines (although model A1/ model B! etc...)
  . in /orig T1ttt_lipstick.C has no match on PhysicsResultsSUS
  . in /orig T1ttt_!LimitsOnCarpet.C has no match on PhysicsResultsSUS
  . T1tt_!AcceptanceCarpet.root > fig10a
  . no .C or .root files on PhysicsResultsSUS!, just .pdf and .png
 * '''There are no conditions or constraints.'''

----
__ SUS12018: __

 * ss:8 OK
 * lumi: 4.04 OK
 * pas: OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: OK
 * publishedData: NA
 * axes: NA
 * orig:   . no data in /orig, no sms.root
 * '''No digitized data available online'''

----
__ SUS12022: __

 * ss:8 OK
 * lumi: 9.2 OK
 * pas: SUS-12-022 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: OK
 * publishedData: True
 * axes: -> ordering changed
 * orig:
  . limit_tchiwz > exclusion_tchiwz OK, but additional line available called "observed 2l2j only" in PhysicsResultsSUS
  . limit_tchipchimslepsnu050 > exclusion_tchipmslepnu changed
  . limit_tchichipmslepstau005 > exclusion_tchislepsnu_2a_0_05 small changes in error line + additional line
  . limit_tchichipmslepl005 > exclusion_tchislepsnu_2i_0_05 OK, but additional line "observed SS only"
  . limit_tchichipmstaustau050 > exclusion_tchistausnu_0_5 changed
  . limit_tslepslep > exclusion_tslepslep changed
  . limit_tchichipmslepl095 > exclusion_tchislepsnu_2i_0_95 OK
  . limit_tchichipmslepl050 > exclusion_tchislepsnu_2i_0_5 OK
  . limit_tchichipmslepstau095 > exclusion_tchislepsnu_2a_0_95 changed
  . limit_tchichipmslepstau050 > exclusion_tchislepsnu_2a_0_5 OK

----
__ SUS12024: __

 * ss:8 OK
 * lumi:19.4 OK
 * pas:SUS-12-024 OK
 * arxiv: OK
 * publication: OK
 * URL: OK
 * publishedData: True OK
 * axes: OK
 * orig:   . limit_t5ttttlsp050 > t5ttttra2bxsec OK
  . limit_t1bbbb > t1bbbb_exclusions_corrected OK
  . limit_t1tttt > t1tttt_exclusions_corrected OK
  . limit_t5ttttm11000 > t1r1rra2vxsec OK
  . two additional plots available on PhysicsResultsSUS
 * '''additional plots with too many intermediate particles (not considered)'''

----
__ SUS12026: updated with more data above __

 * ss:8 OK
 * lumi: 9.2 OK
 * pas: SUS-12-026 OK
 * arxiv: NA OK
 * publication: NA
 * URL: OK
 * publishedData: True OK
 * axes: OK
 * superseded_by: OK
 * orig:   . expectedlimit_t1tttt > curve_t1tttt_overlay_expected OK
  . approved_contours_T1tttt.root from /orig is not available on PhysicsResultsSUS
  . Limit_T1tttt.root OK (available on PhysicsResultsSUS and in /orig)

----
__ SUS12028: __

 * ss: 8 OK
 * lumi: 11.7 OK
 * pas: SUS-12-028 OK
 * arxiv: OK
 * publication: OK
 * URL: OK
 * publishedData: True OK
 * axes: '''what's going on with this field?'''
 * orig:   . all plots are smoothened on PhysicsResultsSUS
  . limit_t2bb > t2bb OK
  . limit_t1bbbb > t1bbbb OK
  . limit_t1tttt > t1tttt OK (edge in theory line is corrected on PhysicsResultsSUS)
  . limit_t1 > t1 OK
  . limit_t2tt > t2tt OK
  . expectedlimitp1_t2 > t2 OK

----
__ SUS13002: __

 * ss: 8 OK
 * lumi: 19.5 OK
 * pas: SUS-13-002 OK
 * arxiv: NA ->http://arxiv.org/abs/1404.5801 added to convert.py
 * publication: NA / accepted by PRD
 * URL: OK
 * publishedData: True OK
 * axes: OK
 * orig:   . expectedlimit_t1tttt > curve_t1tttt_overlay_observed OK
  . expectedlimit_t6ttwwlsp050 > curve_t6ttww_overlay_observed OK

----
__ SUS13004: !!!update above in SUS-14-011 __

 * ss: 8 OK
 * lumi: 19.3 OK
 * pas: SUS-13-004 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: OK
 * publishedData: True OK
 * axes: OK
 * superseeded_by: OK
 * orig:   . expectedlimitp1_t1bbbb > t1bbbbrazorxsec OK
  . expectedlimitp1_t1tttt > t1ttttrazorxsec OK
  . expectedlimitp1_t2tt > t2ttrazorxsec OK

----
__ SUS13006: __

 * ss: 8 OK
 * lumi: 19.5 OK
 * pas: SUS-13-006 OK
 * arxiv: NA -> http://arxiv.org/abs/1405.7570 added to convert.py
 * publication: NA / accepted by EPJC
 * URL: OK
 * publishedData: True OK
 * axes: wrong order -> changed in convert.py
 * orig:   . plots ok

----
__ SUS13007: __

 * ss: 8 ok
 * lumi: 19.3 OK
 * pas: SUS-13-007 OK
 * arxiv: OK
 * publication: OK
 * URL: OK
 * publishedData: True ??
 * axes: OK
 * orig:   . efficiency_T1tttt > combLimit_T1tttt_b.pdf EL Ok, but different histo on PhysicsResultsSUS
  . new plots and EL on PhysicsResultsSUS available

----
__ SUS13007LS: __

 * no PhysicsResultsSUS entry
 * ''' This is a private analysis'''

----
__ SUS13008: __

 * ss: 8 OK
 * lumi: 19.5 OK
 * pas: SUS-13-008 OK
 * arxiv: no entry OK
 * publication: no entry OK
 * URL: OK
 * publishedData: True ??
 * axes: OK (?) LSP050 ?
 * orig:   . expectedlimit_t7btbtwwm3150 > T71503lbXSEC
  . expectedlimit_t6ttwwx125 > T6x083lbXSEC
  . expectedlimit_t6bbzzd110 > T6bbZZXSEC
  . expectedlimit_t7btbtwwm3300 > T73003lbXSEC
  . expectedlimit_t6ttwwlsp050 > T63lbXSEC changed
  . expectedlimit_t5ttttlsp050 > T53lbXSEC
  . expectedlimit_t1tttt > T13lbXSEC
  . expectedlimit_t6ttwwx200 > T6x053lbXSEC
  . expectedlimit_t1ttttpieter not available on PhysicsResultsSUS, but in /orig
 * lastUpdate: 2014/09/26
 * checked: OK
 * '''comment: FIXME need to check T6bbZZ if it is still off by a factor of 100''' what is happening here?

----
__ SUS13009: __

 * ss: 8 OK
 * lumi: 19.7 OK
 * pas: SUS-13-009 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: OK
 * publishedData: NA ??
 * axes: OK
 * orig:   . expectedlimit_t2fvttcc > limits_stopDM
  . looks different, but OK according to VM
 * lastUpdate: 2014/09/26
 * checked: no entry
 * ''' No digitized data available online'''
 * ''' Analysis marked private'''

----
__ SUS13011: __

 * ss: 8 OK
 * lumi: 19.5 OK
 * pas: SUS-13-011 OK
 * arxiv: OK
 * publication: OK
 * URL: OK
 * publishedData: True
 * axes: changed order in convert.py
 * orig:   . limit_t6bbww075 > fig10d error lines missing
  . limit_t2tt > fig10a changed  (+ additional right handed top)
  . limit_t6bbww025 > fig10b error lines
  . limit_t6bbww050 > fig10c limit_t6... has line which is not available on PhysicsResultsSUS '''Check this'''
 * lastUpdate: 2014/09/26
 * checked: T2tt: VM, T6bbWW: VM

----
__ SUS13012: __

 * ss: 8 OK
 * lumi: 19.5 OK
 * pas: SUS-13-012 OK
 * arxiv: OK
 * publication: OK
 * URL: OK
 * publishedData: NA
 * axes: OK
 * orig:   . expectedlimit_t1tttt > fig_7c EL changed
  . expectedlimit_t2 > fig_7a EL changed (cut off)
  . expectedlimit_t1 > fig_7b empty area in hist ? '''check this'''
  . additional SUS13012_!XsecLimits_T5VV.root available on PhysicsResultsSUS '''check this'''
 * lastUpdate: 2014/09/26
 * checked: T1: VM, T2: VM

----
'''check this analysis''' __ SUS13013: __

 * ss: 8 OK
 * lumi: 19.5 OK
 * pas: SUS-13-013 OK
 * arxiv: OK
 * publication: OK
 * URL: OK
 * publishedData: False OK
 * axes: two entries ... which ordering?
 * orig:   . expectedlimit_t7btbtwwm3150 unable to compare
  . expectedlimit_t6ttwwx125 unable to compare
  . expectedlimit_t5ww020 > figure7_c1a OK, smoothened on PhysicsResultsSUS
  . expectedlimit_t7btbtwwm3300 unable to compare
  . expectedlimit_T1tttt > Figure5_A1 OK
  . expectedlimit_t5ww050 > Figure7_C1b OK
  . unable to compare remaining 3 plots
 * lastUpdate: 2014/09/26
 * checked: T6ttWW: VM, T5tttt: VM, T5WW: VM, T1tttt: VM

----
__ SUS13014: __

 * ss: 8 OK
 * lumi: 19.5 FALSE (19.7 -> changed in convert.py)
 * pas: SUS-13-014 OK
 * arxiv: OK
 * publication: OK
 * URL: OK
 * publishedData: True
 * axes: no entries
 * orig:   . limit_??? (sic) > Excl_bin3_met-cs OK, but name should be changed
 * lastUpdate: 2014/09/26
 * checked: no entry

''' this is a Gravitino LSP analysis, not priority at the moment'''

----
__ SUS13015: __

'''In principle not a private analysis, but no digital data is available'''

 * ss: 8 OK
 * lumi: 19.4 OK
 * pas: SUS-13-015 OK
 * arxiv: no entry OK
 * publication: no entry / OK
 * URL: OK
 * publishedData: NA
 * axes: OK
 * orig:   . limit_t2tt > t2tt_alt_combined_all_fulltoysxsec EL is cut off
 * lastUpdate: 2014/09/26
 * checked: no entry

----
__ SUS13016: __

 * ss: 8 OK
 * lumi: 19.7 Ok
 * pas: SUS-13-016 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: OK
 * publishedData: True OK
 * axes: OK
 * orig:   . limit_t1tttt > xsex_contann_n4b2y1_exp-obs-madb_smoothnew_mad3fg OK
 * lastUpdate: 2014/09/30
 * checked: T1tttt: VM

----
__ SUS13017: __

 * ss: 8 OK
 * lumi: 19.5 OK
 * pas: SUS-13-017 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: OK
 * publishedData: True OK
 * axes: OK
 * orig:   . limit_tchichipmhw > exclusion_wino2d_dow-jg-rg OK
 * lastUpdate: 2014/09/30
 * checked: TChiChipmHW: VM

----
__ SUS13018: __

 * ss: 8 OK
 * lumi: 19.4 OK
 * pas: SUS-13-018 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: OK
 * publishedData: True OK
 * axes: OK
 * orig:   . expectedlimit_t2bb > t2bbxsec OK
 * lastUpdate: 2014/09/18
 * checked: no entry

----
__ SUS13019: __

 * ss: 8 OK
 * lumi: 19.5 OK
 * pas: SUS-13-019 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: OK
 * publishedData: True ??
 * axes: OK
 * orig:   . limit_t1bbbb > t1bbbb_mt2_xsec OK
  . limit_t1 > t1qqqq_mt2_interpolated_xsec hole in histogram?
  . limit_t2 + limit_t2_onesq > t2qq_mt2_xsec OK
  . limit_t5whd200 > t5wh_ultimate_xsec OK, but has additional 2sigma line
  . limit_t2bb > t2bb_mt2_xsec OK, 2sigma
  . limit_t1tttt > t1tttt_mt2_xsec OK
  . limit_t2tt > t2tt_mt2_smooth_xsec OK
 * lastUpdate: 2014/09/30
 * checked: not yet assigned

----
__ SUS13021: __

 * ss: 8 OK
 * lumi: 19.5 OK
 * pas: SUS-13-021 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: OK
 * publishedData: True -> ??
 * axes: OK
 * orig:   . hist looks OK, but no EL although one is available on PhysicsResultsSUS
 * lastUpdate: 2014/10/01
 * checked: not yet assigned

----
__ SUS13022: __

''' Incomplete, several fields missing from info.txt'''

 * ss: 8 OK
 * lumi: 19.5 OK
 * pas: SUS-13-022 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: -> added cmspublic in convert.py
 * publishedData: False OK
 * axes: NA
 * orig:   . /orig is empty, no data available on PhysicsResultsSUS
 * lastUpdate: 2014/10/01
 * checked: not yet assigned

----
__ SUS13024: __

 * ss: 8 OK
 * lumi: 19.5 OK
 * pas: SUS-13-024 OK
 * arxiv: OK
 * publication: OK
 * URL:  -> added physics results in convert.py
 * publishedData: True OK
 * axes: OK
 * orig:   . expectedlimit_t6tthhd175 > fig5a_sub1 OK
  . expectedlimit_t6ttzzd175 > fig5brangeleft Ok
  . both plots from "alternative version of plots with limits on susy parameters", new plots available under "interpretation for individual channels" on PhysicsResultsSUS
 * lastUpdate: 2014/09/18
 * checked: not yet assigned

----
__ SUS14002: __ ''' Incomplete, no sms.py? '''

 * ss: 8 OK
 * lumi: 19.5 OK
 * pas: SUS-14-002 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL:   -> added physicsresults in convert.py
 * publishedData: False OK
 * axes: OK
 * orig:   . no hist in sms.py, although one is available with ELs on PhysicsResultsSUS!! ("exclusion_wino2d_ab-dme-dmm-dow-jg-rg-overlay_observed")
 * lastUpdate: 2014/10/01
 * checked: !#!"TChiChipmHW: VM"

----
__ SUS14011: __ ''' Seems updated, change published data to true, no checked by entry'''

 * ss: 8 OK
 * lumi: 19.3 FALSE -> changed in convert.py
 * pas: SUS-14-011 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL:-> added physicsresults in convert.py
 * publishedData: False
 * axes: -> changed order in convert.py
 * orig:   . no histograms in sms.root, just EL although full plots with histogram available on PhysicsResultsSUS
 * lastUpdate: 2014/10/01
 * checked: !#! "AL SuK"

== 2011 ==
----------
__ SUS11003: __

 * ss: 7 OK
 * lumi: 1.1 OK
 * pas: SUS-11-003 OK
 * arxiv: OK
 * publication: OK
 * URL: OK
 * publishedData: NA
 * axes: NA
 * orig:   . limit_T1 > h_limit_T1_alphaT OK
  . limit_T1 > h_limit_T2_alphaT OK
  . limit_T5ZZ > h_limit_T5zz_alphaT_limit OK
  . efficiency_T5ZZ > h_eff_T5zz_alphaT_efficiency OK
  . two more efficiency maps available on !PhysicsResults (not in sms.root)
 * '''There are no conditions or constraints.'''

----
__ SUS11004: Updated with full 2011 data and published (see above) __

 * ss: 7 OK
 * lumi: 1.1 OK
 * pas: SUS-11-004 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: OK
 * publishedData: NA
 * axes: NA
 * orig:   . limit_T1 > h_limitRA2_T1_best OK
  . limit_T2 > h_limitRA2_T2_best OK
  . limit_T5zz > h_limitR2_T5zz_best OK
  . efficiency maps from sms.root cannot be found on !PhysicsResults
 * '''There are no conditions or constraints.'''

----
__ SUS11005: Updated with full 2011 data and published (see above) __

 * ss: 7 OK
 * lumi: 1.1 OK
 * pas: SUS-11-005 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: OK
 * publishedData: NA
 * axes: NA
 * orig:   . limit_T1bbbb > h_limit_MT2b_T1bbbb OK
  . efficiency_T1bbbb > h_eff_MT2b_T1bbbb OK
 * '''There are no conditions or constraints.'''

----
__ SUS11006: __

 * ss: 7 OK
 * lumi: 1.1 OK
 * pas: SUS-11-006
 * arxiv: NA OK
 * publication: NA OK
 * URL: OK
 * publishedData: NA
 * axes: NA
 * orig:   . limit_T1bbbb > bestUL_T1bbbb_officialCLsCustom OK
  . limit_T1tttt > h_limit_T1tttt EL changed!
  . efficiency_T1bbbb > effAtBestUL_T1bbbb_officialCLsCustom OK
  . efficiency_T1tttt > h_eff_RA2b_best_T1tttt OK
  . bestsel_T1bbbb > bestSelection_T1bbbb_officialCLsCustom OK
  . bestsel_T1tttt > h_eff_RA2b_best_T1tttt_sel OK
 * '''There are no conditions or constraints.'''

----
__ SUS11010: Updated with full 2011 data and published (see above) -> PhysicsResultsSUS110105fb __

 * ss: 7 OK
 * lumi: 1.1 Wrong
 * pas: SUS-11-010
 * arxiv: NA Wrong
 * publication: NA Wrong
 * URL: OK, but updated version exists on !PhysicsResults
 * publishedData: NA
 * axes: NA
 * orig:   . limit_T1tttt > xSec_T1tttt_SS OK
  . new plots available on PhysicsResultsSUS11010 and PhysicsResultsSUS110105fb
 * '''There are no conditions or constraints.'''
