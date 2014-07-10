#acl +DeveloperGroup:read,write,revert -All:write,read Default 
<<LockedPage()>>

= Test: List Of Analyses =
List of analyses and topologies in the SMS results database that has been used in [[http://link.springer.com/article/10.1140/epjc/s10052-014-2868-5|EPJC May 2014, 74:2868]].
It has been created with the [[http://smodels.hephy.at/gitweb/?p=smodels-tools.git;a=blob;f=bin/listOfAnalyses.py;h=33bc2e9b0eb1854f475b847928a11a1ae6d3098e;hb=refs/heads/develop|listOfAnalyses.py]] tool. 
The list has been created from the database version 0.99/extended.
There is also an SmsDictionary.

 * Has Condition: lists, whether a special condition is required in order for the constraint to be applicable.
 * Data published in digital form: has the experiment published the data in digital form? (e.g. as a ROOT file, or a HEPDATA table).

To experiment: [[#CMS|CMS]], [[#ATLAS|ATLAS]]


== CMS ==
<<Anchor(CMS)>>
Section: [[#CMShadronic|hadronic]], [[#CMSthirdgen|thirdgen]], [[#CMSdirectslep|directslep]], [[#CMSeweakino|eweakino]]

=== hadronic ===
<<Anchor(CMShadronic)>>

||'''Analysis''' ||'''Topology''' ||'''Constraint''' ||'''Has Condition?''' ||'''Data published in digital form?''' ||
||<|3> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS11022|SUS11022]]|| {{http://smodels.hephy.at/feyn/T1bbbb_feyn.png||height="150"}} || `["[[['b','b']],[['b','b']]]", '']` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T2_feyn.png||height="150"}} || `["[[['jet']],[['jet']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T1_feyn.png||height="150"}} || `["[[['jet','jet']],[['jet','jet']]]", '']` || Yes || Yes ||
|| [[http://arxiv.org/abs/1207.1798|SUS12002]]|| {{http://smodels.hephy.at/feyn/T1_feyn.png||height="150"}} || `["[[['jet','jet']],[['jet','jet']]]", '']` || Yes || Yes ||
|| [[http://arxiv.org/abs/1207.1798|SUS12002b]]|| {{http://smodels.hephy.at/feyn/T1bbbb_feyn.png||height="150"}} || `["[[['b','b']],[['b','b']]]", '']` || Yes || Yes ||
|| [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12005|SUS12005]]|| {{http://smodels.hephy.at/feyn/T2_feyn.png||height="150"}} || `["[[['jet']],[['jet']]]"]` || Yes || Yes ||
||<|4> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12011|SUS12011]]|| {{http://smodels.hephy.at/feyn/T5ZZInc_feyn.png||height="150"}} || `['']` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T1bbbb_feyn.png||height="150"}} || `["[[['b','b']],[['b','b']]]", '']` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T2_feyn.png||height="150"}} || `["[[['jet']],[['jet']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T1_feyn.png||height="150"}} || `["[[['jet','jet']],[['jet','jet']]]", '']` || Yes || Yes ||
|| [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12024|SUS12024]]|| {{http://smodels.hephy.at/feyn/T1bbbb_feyn.png||height="150"}} || `["[[['b','b']],[['b','b']]]", '']` || Yes || Yes ||
||<|3> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12028|SUS12028]]|| {{http://smodels.hephy.at/feyn/T1bbbb_feyn.png||height="150"}} || `["[[['b','b']],[['b','b']]]", '']` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T2_feyn.png||height="150"}} || `["[[['jet']],[['jet']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T1_feyn.png||height="150"}} || `["[[['jet','jet']],[['jet','jet']]]", '']` || Yes || Yes ||
|| [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13004|SUS13004]]|| {{http://smodels.hephy.at/feyn/T1bbbb_feyn.png||height="150"}} || `["[[['b','b']],[['b','b']]]", '']` || Yes || Yes ||
||<|2> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13012|SUS13012]]|| {{http://smodels.hephy.at/feyn/T2_feyn.png||height="150"}} || `["[[['jet']],[['jet']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T1_feyn.png||height="150"}} || `["[[['jet','jet']],[['jet','jet']]]", '']` || Yes || Yes ||
|| [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13013|SUS13013]]|| {{http://smodels.hephy.at/feyn/T5WW_feyn.png||height="150"}} || `["[[['jet','jet'],['W']],[['jet','jet'],['W']]]", "[[['jet', 'jet'], ['W']], [['jet', 'jet'], ['W']]]"]` || Yes || Yes ||
||<|4> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13019|SUS13019]]|| {{http://smodels.hephy.at/feyn/T5WH_feyn.png||height="150"}} || `["[[['jet','jet'],['W']],[['jet','jet'],['higgs']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T1bbbb_feyn.png||height="150"}} || `["[[['b','b']],[['b','b']]]", '']` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T2_feyn.png||height="150"}} || `["[[['jet']],[['jet']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T1_feyn.png||height="150"}} || `["[[['jet','jet']],[['jet','jet']]]", '']` || Yes || Yes ||
|| [[https://twiki.cern.ch/twiki/bin/viewauth/CMS/PhysicsResultsSUS14011|SUS14011]]|| {{http://smodels.hephy.at/feyn/T1bbbb_feyn.png||height="150"}} || `["[[['b','b']],[['b','b']]]", '']` || Yes || Yes ||
=== thirdgen ===
<<Anchor(CMSthirdgen)>>

||'''Analysis''' ||'''Topology''' ||'''Constraint''' ||'''Has Condition?''' ||'''Data published in digital form?''' ||
||<|2> [[|DileptonicStop8TeV]]|| {{http://smodels.hephy.at/feyn/T2tt_feyn.png||height="150"}} || `["[[['t']],[['t']]]", '', "[[['t+']],[['t-']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T6bbWW_feyn.png||height="150"}} || `["[[['b'],['W']],[['b'],['W']]]", '', "[[['b'],['W+']],[['b'],['W-']]]"]` || Yes || Yes ||
||<|2> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS11022|SUS11022]]|| {{http://smodels.hephy.at/feyn/T2tt_feyn.png||height="150"}} || `["[[['t']],[['t']]]", '', "[[['t+']],[['t-']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T2bb_feyn.png||height="150"}} || `["[[['b']],[['b']]]"]` || Yes || Yes ||
|| [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS11030|SUS11030]]|| {{http://smodels.hephy.at/feyn/T2tt_feyn.png||height="150"}} || `["[[['t']],[['t']]]", '', "[[['t+']],[['t-']]]"]` || Yes || Yes ||
||<|2> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12028|SUS12028]]|| {{http://smodels.hephy.at/feyn/T2tt_feyn.png||height="150"}} || `["[[['t']],[['t']]]", '', "[[['t+']],[['t-']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T2bb_feyn.png||height="150"}} || `["[[['b']],[['b']]]"]` || Yes || Yes ||
|| [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13002|SUS13002]]|| {{http://smodels.hephy.at/feyn/T6ttWW_feyn.png||height="150"}} || `["[[['t+'],['W-']],[['t+'],['W-']]]+[[['t-'],['W+']],[['t-'],['W+']]]+[[['t+'],['W-']],[['t-'],['W+']]]", "[[['t'],['W']],[['t'],['W']]]", "[[['t+'],['W-']],[['t-'],['W+']]]"]` || Yes || Yes ||
|| [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13004|SUS13004]]|| {{http://smodels.hephy.at/feyn/T2tt_feyn.png||height="150"}} || `["[[['t']],[['t']]]", '', "[[['t+']],[['t-']]]"]` || Yes || Yes ||
||<|2> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13008|SUS13008]]|| {{http://smodels.hephy.at/feyn/T6ttWW_feyn.png||height="150"}} || `["[[['t+'],['W-']],[['t+'],['W-']]]+[[['t-'],['W+']],[['t-'],['W+']]]+[[['t+'],['W-']],[['t-'],['W+']]]", "[[['t'],['W']],[['t'],['W']]]", "[[['t+'],['W-']],[['t-'],['W+']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T6bbZZ_feyn.png||height="150"}} || `["[[['b'],['Z']],[['b'],['Z']]]"]` || Yes || Yes ||
||<|2> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13011|SUS13011]]|| {{http://smodels.hephy.at/feyn/T2tt_feyn.png||height="150"}} || `["[[['t']],[['t']]]", '', "[[['t+']],[['t-']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T6bbWW_feyn.png||height="150"}} || `["[[['b'],['W']],[['b'],['W']]]", '', "[[['b'],['W+']],[['b'],['W-']]]"]` || Yes || Yes ||
|| [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13013|SUS13013]]|| {{http://smodels.hephy.at/feyn/T6ttWW_feyn.png||height="150"}} || `["[[['t+'],['W-']],[['t+'],['W-']]]+[[['t-'],['W+']],[['t-'],['W+']]]+[[['t+'],['W-']],[['t-'],['W+']]]", "[[['t'],['W']],[['t'],['W']]]", "[[['t+'],['W-']],[['t-'],['W+']]]"]` || Yes || Yes ||
|| [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13015|SUS13015]]|| {{http://smodels.hephy.at/feyn/T2tt_feyn.png||height="150"}} || `["[[['t']],[['t']]]", '', "[[['t+']],[['t-']]]"]` || Yes || Yes ||
|| [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13018|SUS13018]]|| {{http://smodels.hephy.at/feyn/T2bb_feyn.png||height="150"}} || `["[[['b']],[['b']]]"]` || Yes || Yes ||
||<|2> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13019|SUS13019]]|| {{http://smodels.hephy.at/feyn/T2tt_feyn.png||height="150"}} || `["[[['t']],[['t']]]", '', "[[['t+']],[['t-']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T2bb_feyn.png||height="150"}} || `["[[['b']],[['b']]]"]` || Yes || Yes ||
|| [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13021|SUS13021]]|| {{http://smodels.hephy.at/feyn/T6ttHH_feyn.png||height="150"}} || `["[[['higgs'],['t']],[['higgs'],['t']]]"]` || Yes || Yes ||
||<|2> [[https://cds.cern.ch/record/1664552?ln=en|SUS13024]]|| {{http://smodels.hephy.at/feyn/T6ttZZ_feyn.png||height="150"}} || `["[[['Z'],['t']],[['Z'],['t']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T6ttHH_feyn.png||height="150"}} || `["[[['higgs'],['t']],[['higgs'],['t']]]"]` || Yes || Yes ||
|| [[https://twiki.cern.ch/twiki/bin/viewauth/CMS/PhysicsResultsSUS14011|SUS14011]]|| {{http://smodels.hephy.at/feyn/T2tt_feyn.png||height="150"}} || `["[[['t']],[['t']]]", '', "[[['t+']],[['t-']]]"]` || Yes || Yes ||
=== directslep ===
<<Anchor(CMSdirectslep)>>

||'''Analysis''' ||'''Topology''' ||'''Constraint''' ||'''Has Condition?''' ||'''Data published in digital form?''' ||
|| [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12022|SUS12022]]|| {{http://smodels.hephy.at/feyn/TSlepSlep_feyn.png||height="150"}} || `["[[['l+']],[['l-']]]", "[[['e+']],[['e-']]]+[[['mu+']],[['mu-']]]"]` || Yes || Yes ||
|| [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13006|SUS13006]]|| {{http://smodels.hephy.at/feyn/TSlepSlep_feyn.png||height="150"}} || `["[[['l+']],[['l-']]]", "[[['e+']],[['e-']]]+[[['mu+']],[['mu-']]]"]` || Yes || Yes ||
=== eweakino ===
<<Anchor(CMSeweakino)>>

||'''Analysis''' ||'''Topology''' ||'''Constraint''' ||'''Has Condition?''' ||'''Data published in digital form?''' ||
||<|2> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsEXO11045SUS11013, https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS11016|SUS11013]]|| {{http://smodels.hephy.at/feyn/TChiWZ_feyn.png||height="150"}} || `["[[['W']],[['Z']]]", '']` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/TChiChipmSlepL_feyn.png||height="150"}} || `["2.*([[['L'],['L']],[['L'],['nu']]] + [[['L'],['L']],[['nu'],['L']]])", '']` || Yes || Yes ||
||<|2> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12006|SUS12006COMB]]|| {{http://smodels.hephy.at/feyn/TChiWZ_feyn.png||height="150"}} || `["[[['W']],[['Z']]]", '']` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/TChiChipmSlepL_feyn.png||height="150"}} || `["2.*([[['L'],['L']],[['L'],['nu']]] + [[['L'],['L']],[['nu'],['L']]])", '']` || Yes || Yes ||
|| [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12006|SUS12006MET]]|| {{http://smodels.hephy.at/feyn/TChiChipmSlepL_feyn.png||height="150"}} || `["2.*([[['L'],['L']],[['L'],['nu']]] + [[['L'],['L']],[['nu'],['L']]])", '']` || Yes || Yes ||
|| [[None|SUS12006ML]]|| {{http://smodels.hephy.at/feyn/TChiWZ_feyn.png||height="150"}} || `["[[['W']],[['Z']]]", '']` || Yes || Yes ||
||<|2> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12006|SUS12006MT]]|| {{http://smodels.hephy.at/feyn/TChiWZ_feyn.png||height="150"}} || `["[[['W']],[['Z']]]", '']` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/TChiChipmSlepL_feyn.png||height="150"}} || `["2.*([[['L'],['L']],[['L'],['nu']]] + [[['L'],['L']],[['nu'],['L']]])", '']` || Yes || Yes ||
||<|5> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12022|SUS12022]]|| {{http://smodels.hephy.at/feyn/TChiWZ_feyn.png||height="150"}} || `["[[['W']],[['Z']]]", '']` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/TChiChipmStauStau_feyn.png||height="150"}} || `["[[['ta'],['ta']],[['nu'],['ta']]]", "2*([[['ta'],['ta']],[['nu'],['ta']]]+[[['ta'],['ta']],[['ta'],['nu']]])"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/TChiChipmSlepStau_feyn.png||height="150"}} || `["[[['L'],['L']],[['nu'],['ta']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/TChiChipmSlepL_feyn.png||height="150"}} || `["2.*([[['L'],['L']],[['L'],['nu']]] + [[['L'],['L']],[['nu'],['L']]])", '']` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/TChipChimSlepSnu_feyn.png||height="150"}} || `["[[['L-'],['nu']],[['nu'],['L+']]] + [[['L+'],['nu']],[['nu'],['L-']]] + [[['L+'],['nu']],[['L-'],['nu']]] + [[['nu'],['L+']],[['nu'],['L-']]]", "[[['L-'],['nu']],[['nu'],['L+']]] + [[['L+'],['nu']],[['nu'],['L-']]] + [[['L+'],['nu']],[['L-'],['nu']]] +[[['nu'],['L+']],[['nu'],['L-']]]"]` || Yes || Yes ||
||<|5> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13006|SUS13006]]|| {{http://smodels.hephy.at/feyn/TChiWZ_feyn.png||height="150"}} || `["[[['W']],[['Z']]]", '']` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/TChiChipmStauStau_feyn.png||height="150"}} || `["[[['ta'],['ta']],[['nu'],['ta']]]", "2*([[['ta'],['ta']],[['nu'],['ta']]]+[[['ta'],['ta']],[['ta'],['nu']]])"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/TChiChipmSlepStau_feyn.png||height="150"}} || `["[[['L'],['L']],[['nu'],['ta']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/TChiChipmSlepL_feyn.png||height="150"}} || `["2.*([[['L'],['L']],[['L'],['nu']]] + [[['L'],['L']],[['nu'],['L']]])", '']` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/TChipChimSlepSnu_feyn.png||height="150"}} || `["[[['L-'],['nu']],[['nu'],['L+']]] + [[['L+'],['nu']],[['nu'],['L-']]] + [[['L+'],['nu']],[['L-'],['nu']]] + [[['nu'],['L+']],[['nu'],['L-']]]", "[[['L-'],['nu']],[['nu'],['L+']]] + [[['L+'],['nu']],[['nu'],['L-']]] + [[['L+'],['nu']],[['L-'],['nu']]] +[[['nu'],['L+']],[['nu'],['L-']]]"]` || Yes || Yes ||
|| [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13017|SUS13017]]|| {{http://smodels.hephy.at/feyn/TChiChipmHW_feyn.png||height="150"}} || `["[[['higgs']],[['W']]]"]` || Yes || Yes ||
|| [[https://twiki.cern.ch/twiki/bin/viewauth/CMS/PhysicsResultsSUS14002|SUS14002]]|| {{http://smodels.hephy.at/feyn/TChiChipmHW_feyn.png||height="150"}} || `["[[['higgs']],[['W']]]"]` || Yes || Yes ||

== ATLAS ==
<<Anchor(ATLAS)>>
Section: [[#ATLAShadronic|hadronic]], [[#ATLASthirdgen|thirdgen]], [[#ATLASdirectslep|directslep]], [[#ATLASeweakino|eweakino]]

=== hadronic ===
<<Anchor(ATLAShadronic)>>

||'''Analysis''' ||'''Topology''' ||'''Constraint''' ||'''Has Condition?''' ||'''Data published in digital form?''' ||
||<|4> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/|ATLAS_CONF_2013_007]]|| {{http://smodels.hephy.at/feyn/T8ChiSlep_feyn.png||height="150"}} || `['Not yet assigned']` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T1tbtb_feyn.png||height="150"}} || `["[[['t','b']],[['t','b']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T7ChiSlep_feyn.png||height="150"}} || `['Not yet assigned']` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T5WW_feyn.png||height="150"}} || `["[[['jet','jet'],['W']],[['jet','jet'],['W']]]", "[[['jet', 'jet'], ['W']], [['jet', 'jet'], ['W']]]"]` || Yes || Yes ||
||<|5> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/|ATLAS_CONF_2013_047]]|| {{http://smodels.hephy.at/feyn/TGQ_feyn.png||height="150"}} || `["[[['jet','jet']],[['jet']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T6WW_feyn.png||height="150"}} || `["[[['jet'],['W+']],[['jet'],['W-']]]", "[[['jet'], ['W']], [['jet'], ['W']]]", "[[['jet'],['W']],[['jet'],['W']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T2_feyn.png||height="150"}} || `["[[['jet']],[['jet']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T1_feyn.png||height="150"}} || `["[[['jet','jet']],[['jet','jet']]]", '']` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T5WW_feyn.png||height="150"}} || `["[[['jet','jet'],['W']],[['jet','jet'],['W']]]", "[[['jet', 'jet'], ['W']], [['jet', 'jet'], ['W']]]"]` || Yes || Yes ||
||<|2> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-061/|ATLAS_CONF_2013_061]]|| {{http://smodels.hephy.at/feyn/T1tbtb_feyn.png||height="150"}} || `["[[['t','b']],[['t','b']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T1bbbb_feyn.png||height="150"}} || `["[[['b','b']],[['b','b']]]", '']` || Yes || Yes ||
||<|2> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/|ATLAS_CONF_2013_062]]|| {{http://smodels.hephy.at/feyn/T6WW_feyn.png||height="150"}} || `["[[['jet'],['W+']],[['jet'],['W-']]]", "[[['jet'], ['W']], [['jet'], ['W']]]", "[[['jet'],['W']],[['jet'],['W']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T5WW_feyn.png||height="150"}} || `["[[['jet','jet'],['W']],[['jet','jet'],['W']]]", "[[['jet', 'jet'], ['W']], [['jet', 'jet'], ['W']]]"]` || Yes || Yes ||
||<|2> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-089/|ATLAS_CONF_2013_089]]|| {{http://smodels.hephy.at/feyn/T6WW_feyn.png||height="150"}} || `["[[['jet'],['W+']],[['jet'],['W-']]]", "[[['jet'], ['W']], [['jet'], ['W']]]", "[[['jet'],['W']],[['jet'],['W']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T5WW_feyn.png||height="150"}} || `["[[['jet','jet'],['W']],[['jet','jet'],['W']]]", "[[['jet', 'jet'], ['W']], [['jet', 'jet'], ['W']]]"]` || Yes || Yes ||
=== thirdgen ===
<<Anchor(ATLASthirdgen)>>

||'''Analysis''' ||'''Topology''' ||'''Constraint''' ||'''Has Condition?''' ||'''Data published in digital form?''' ||
||<|2> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2012-166/|ATLAS_CONF_2012_166]]|| {{http://smodels.hephy.at/feyn/T2tt_feyn.png||height="150"}} || `["[[['t']],[['t']]]", '', "[[['t+']],[['t-']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T6bbWW_feyn.png||height="150"}} || `["[[['b'],['W']],[['b'],['W']]]", '', "[[['b'],['W+']],[['b'],['W-']]]"]` || Yes || Yes ||
|| [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-001/|ATLAS_CONF_2013_001]]|| {{http://smodels.hephy.at/feyn/T6bbWWoff_feyn.png||height="150"}} || `["[[['b'],['L','nu']],[['b'],['L','nu']]] + [[['b'],['L','nu']],[['b'],['jet','jet']]] + [[['b'],['jet','jet']],[['b'],['jet','jet']]]", "2.3*([[['b'],['L','nu']],[['b'],['jet','jet']]])"]` || Yes || Yes ||
|| [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/|ATLAS_CONF_2013_007]]|| {{http://smodels.hephy.at/feyn/T6ttWW_feyn.png||height="150"}} || `["[[['t+'],['W-']],[['t+'],['W-']]]+[[['t-'],['W+']],[['t-'],['W+']]]+[[['t+'],['W-']],[['t-'],['W+']]]", "[[['t'],['W']],[['t'],['W']]]", "[[['t+'],['W-']],[['t-'],['W+']]]"]` || Yes || Yes ||
|| [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-024/|ATLAS_CONF_2013_024]]|| {{http://smodels.hephy.at/feyn/T2tt_feyn.png||height="150"}} || `["[[['t']],[['t']]]", '', "[[['t+']],[['t-']]]"]` || Yes || Yes ||
|| [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-025/|ATLAS_CONF_2013_025]]|| {{http://smodels.hephy.at/feyn/T6ttZZ_feyn.png||height="150"}} || `["[[['Z'],['t']],[['Z'],['t']]]"]` || Yes || Yes ||
||<|2> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-037/|ATLAS_CONF_2013_037]]|| {{http://smodels.hephy.at/feyn/T2tt_feyn.png||height="150"}} || `["[[['t']],[['t']]]", '', "[[['t+']],[['t-']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T6bbWW_feyn.png||height="150"}} || `["[[['b'],['W']],[['b'],['W']]]", '', "[[['b'],['W+']],[['b'],['W-']]]"]` || Yes || Yes ||
||<|2> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-048/|ATLAS_CONF_2013_048]]|| {{http://smodels.hephy.at/feyn/T2bbWW_feyn.png||height="150"}} || `["[[['b','W']],[['b','W']]]", "[[['b','W+']],[['b','W-']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T6bbWW_feyn.png||height="150"}} || `["[[['b'],['W']],[['b'],['W']]]", '', "[[['b'],['W+']],[['b'],['W-']]]"]` || Yes || Yes ||
|| [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-053/|ATLAS_CONF_2013_053]]|| {{http://smodels.hephy.at/feyn/T2bb_feyn.png||height="150"}} || `["[[['b']],[['b']]]"]` || Yes || Yes ||
|| [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/|ATLAS_CONF_2013_062]]|| {{http://smodels.hephy.at/feyn/T6bbWWoff_feyn.png||height="150"}} || `["[[['b'],['L','nu']],[['b'],['L','nu']]] + [[['b'],['L','nu']],[['b'],['jet','jet']]] + [[['b'],['jet','jet']],[['b'],['jet','jet']]]", "2.3*([[['b'],['L','nu']],[['b'],['jet','jet']]])"]` || Yes || Yes ||
||<|2> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-065/|ATLAS_CONF_2013_065]]|| {{http://smodels.hephy.at/feyn/T2tt_feyn.png||height="150"}} || `["[[['t']],[['t']]]", '', "[[['t+']],[['t-']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T6bbWW_feyn.png||height="150"}} || `["[[['b'],['W']],[['b'],['W']]]", '', "[[['b'],['W+']],[['b'],['W-']]]"]` || Yes || Yes ||
||<|3> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-05/|SUSY_2013_05]]|| {{http://smodels.hephy.at/feyn/T6bbWWon_feyn.png||height="150"}} || `["[[['b'],['W']],[['b'],['W']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T6bbWWoff_feyn.png||height="150"}} || `["[[['b'],['L','nu']],[['b'],['L','nu']]] + [[['b'],['L','nu']],[['b'],['jet','jet']]] + [[['b'],['jet','jet']],[['b'],['jet','jet']]]", "2.3*([[['b'],['L','nu']],[['b'],['jet','jet']]])"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T2bb_feyn.png||height="150"}} || `["[[['b']],[['b']]]"]` || Yes || Yes ||
||<|5> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/|SUSY_2013_15]]|| {{http://smodels.hephy.at/feyn/T6bbWW_feyn.png||height="150"}} || `["[[['b'],['W']],[['b'],['W']]]", '', "[[['b'],['W+']],[['b'],['W-']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T2tt_feyn.png||height="150"}} || `["[[['t']],[['t']]]", '', "[[['t+']],[['t-']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T6bbWWoff_feyn.png||height="150"}} || `["[[['b'],['L','nu']],[['b'],['L','nu']]] + [[['b'],['L','nu']],[['b'],['jet','jet']]] + [[['b'],['jet','jet']],[['b'],['jet','jet']]]", "2.3*([[['b'],['L','nu']],[['b'],['jet','jet']]])"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T2bbWW_feyn.png||height="150"}} || `["[[['b','W']],[['b','W']]]", "[[['b','W+']],[['b','W-']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T2bbWWoff_feyn.png||height="150"}} || `["2.3*([[['b','L','nu']],[['b','jet','jet']]])"]` || Yes || Yes ||
||<|3> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-19/|SUSY_2013_19]]|| {{http://smodels.hephy.at/feyn/T2tt_feyn.png||height="150"}} || `["[[['t']],[['t']]]", '', "[[['t+']],[['t-']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T2bbWW_feyn.png||height="150"}} || `["[[['b','W']],[['b','W']]]", "[[['b','W+']],[['b','W-']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/T6bbWW_feyn.png||height="150"}} || `["[[['b'],['W']],[['b'],['W']]]", '', "[[['b'],['W+']],[['b'],['W-']]]"]` || Yes || Yes ||
=== directslep ===
<<Anchor(ATLASdirectslep)>>

||'''Analysis''' ||'''Topology''' ||'''Constraint''' ||'''Has Condition?''' ||'''Data published in digital form?''' ||
|| [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-049/|ATLAS_CONF_2013_049]]|| {{http://smodels.hephy.at/feyn/TSlepSlep_feyn.png||height="150"}} || `["[[['l+']],[['l-']]]", "[[['e+']],[['e-']]]+[[['mu+']],[['mu-']]]"]` || Yes || Yes ||
|| [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-11/|SUSY_2013_11]]|| {{http://smodels.hephy.at/feyn/TSlepSlep_feyn.png||height="150"}} || `["[[['l+']],[['l-']]]", "[[['e+']],[['e-']]]+[[['mu+']],[['mu-']]]"]` || Yes || Yes ||
|| [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-14/|SUSY_2013_14]]|| {{http://smodels.hephy.at/feyn/TStauStau_feyn.png||height="150"}} || `["[[['ta+']],[['ta-']]]"]` || Yes || Yes ||
=== eweakino ===
<<Anchor(ATLASeweakino)>>

||'''Analysis''' ||'''Topology''' ||'''Constraint''' ||'''Has Condition?''' ||'''Data published in digital form?''' ||
||<|2> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-028/|ATLAS_CONF_2013_028]]|| {{http://smodels.hephy.at/feyn/TChiChipmStauL_feyn.png||height="150"}} || `["2.*([[['nu'],['ta']],[['ta+'],['ta-']]] + [[['ta'],['nu']],[['ta+'],['ta-']]]+[[['nu'],['ta']],[['ta-'],['ta+']]] + [[['ta'],['nu']],[['ta-'],['ta+']]])"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/TChipChimStauSnu_feyn.png||height="150"}} || `["[[['ta-'],['nu']],[['nu'],['ta+']]] + [[['ta+'],['nu']],[['nu'],['ta-']]] + [[['ta+'],['nu']],[['ta-'],['nu']]] + [[['nu'],['ta+']],[['nu'],['ta-']]]"]` || Yes || Yes ||
||<|3> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-035/|ATLAS_CONF_2013_035]]|| {{http://smodels.hephy.at/feyn/TChiWZoff_feyn.png||height="150"}} || `["71.*([[['mu+','mu-']],[['l','nu']]] + [[['e+','e-']],[['l','nu']]])"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/TChiWZon_feyn.png||height="150"}} || `["[[['W']],[['Z']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/TChiChipmSlepL_feyn.png||height="150"}} || `["2.*([[['L'],['L']],[['L'],['nu']]] + [[['L'],['L']],[['nu'],['L']]])", '']` || Yes || Yes ||
|| [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-036/|ATLAS_CONF_2013_036]]|| {{http://smodels.hephy.at/feyn/TChiChiSlepSlep_feyn.png||height="150"}} || `["[[['l+'],['l-']],[['l+'],['l-']]]+[[['l-'],['l+']],[['l-'],['l+']]]+[[['l+'],['l-']],[['l-'],['l+']]]"]` || Yes || Yes ||
|| [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-093/|ATLAS_CONF_2013_093]]|| {{http://smodels.hephy.at/feyn/TChiChipmHW_feyn.png||height="150"}} || `["[[['higgs']],[['W']]]"]` || Yes || Yes ||
||<|3> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-11/|SUSY_2013_11]]|| {{http://smodels.hephy.at/feyn/TChiWZ_feyn.png||height="150"}} || `["[[['W']],[['Z']]]", '']` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/TChipChimSlepSnu_feyn.png||height="150"}} || `["[[['L-'],['nu']],[['nu'],['L+']]] + [[['L+'],['nu']],[['nu'],['L-']]] + [[['L+'],['nu']],[['L-'],['nu']]] + [[['nu'],['L+']],[['nu'],['L-']]]", "[[['L-'],['nu']],[['nu'],['L+']]] + [[['L+'],['nu']],[['nu'],['L-']]] + [[['L+'],['nu']],[['L-'],['nu']]] +[[['nu'],['L+']],[['nu'],['L-']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/TChiWW_feyn.png||height="150"}} || `["[[['W+']],[['W-']]]"]` || Yes || Yes ||
||<|5> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-12/|SUSY_2013_12]]|| {{http://smodels.hephy.at/feyn/TChiChipmStauL_feyn.png||height="150"}} || `["2.*([[['nu'],['ta']],[['ta+'],['ta-']]] + [[['ta'],['nu']],[['ta+'],['ta-']]]+[[['nu'],['ta']],[['ta-'],['ta+']]] + [[['ta'],['nu']],[['ta-'],['ta+']]])"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/TChiWh_feyn.png||height="150"}} || `["[[['W']],[['h']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/TChiWZoff_feyn.png||height="150"}} || `["71.*([[['mu+','mu-']],[['l','nu']]] + [[['e+','e-']],[['l','nu']]])"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/TChiWZon_feyn.png||height="150"}} || `["[[['W']],[['Z']]]"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/TChiChipmSlepL_feyn.png||height="150"}} || `["2.*([[['L'],['L']],[['L'],['nu']]] + [[['L'],['L']],[['nu'],['L']]])", '']` || Yes || Yes ||
||<|2> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-14/|SUSY_2013_14]]|| {{http://smodels.hephy.at/feyn/TChiChipmStauStau_feyn.png||height="150"}} || `["[[['ta'],['ta']],[['nu'],['ta']]]", "2*([[['ta'],['ta']],[['nu'],['ta']]]+[[['ta'],['ta']],[['ta'],['nu']]])"]` || Yes || Yes ||
|| {{http://smodels.hephy.at/feyn/TChipChimStauSnu_feyn.png||height="150"}} || `["[[['ta-'],['nu']],[['nu'],['ta+']]] + [[['ta+'],['nu']],[['nu'],['ta-']]] + [[['ta+'],['nu']],[['ta-'],['nu']]] + [[['nu'],['ta+']],[['nu'],['ta-']]]"]` || Yes || Yes ||
