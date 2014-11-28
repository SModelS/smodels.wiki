## page was renamed from ListOfAnalyses
#acl +DeveloperGroup:read,write,revert -All:write +All:read Default 

= List Of Analyses =
List of analyses and topologies in the SMS results database that has been used in [[http://link.springer.com/article/10.1140/epjc/s10052-014-2868-5|EPJC May 2014, 74:2868]].
It has been created with the [[http://smodels.hephy.at/gitweb/?p=smodels-tools.git;a=blob;f=bin/listOfAnalyses.py;h=33bc2e9b0eb1854f475b847928a11a1ae6d3098e;hb=refs/heads/develop|listOfAnalyses.py]] tool. 
The list has been created from the database version `July2014`.
There is also an SmsDictionary.

 * Has Condition: lists, whether a special condition is required in order for the constraint to be applicable.
 * Data published in digital form: has the experiment published the data in digital form? (e.g. as a ROOT file, or a HEPDATA table).
 * Expected upper limits: has the experiment also published a histogram with the '''expected''' upper limits?

To experiment: [[#CMS|CMS]], [[#ATLAS|ATLAS]]


== CMS ==
<<Anchor(CMS)>>
Section: [[#CMShadronic|hadronic production]], [[#CMSthirdgen|third generation]], [[#CMSdirectslep|direct slepton production]], [[#CMSeweakino|weakino production]]

=== hadronic production ===
<<Anchor(CMShadronic)>>

||<#EEEEEE>'''Analysis''' ||<#EEEEEE>'''#''' ||<#EEEEEE>'''Topology''' ||<#EEEEEE>'''Constraint''' ||<#EEEEEE>'''Has Condition?''' ||<#EEEEEE>'''Data published in digital form?''' ||<#EEEEEE>'''Expected upper limits?''' ||
||||||||||||||||
||<:|3> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS11022|SUS11022]]<<BR>>7 TeV<<BR>> 4.98 fb^-1^|| 1 || {{http://smodels.hephy.at/feyn/T1bbbb_feyn.png||height="150"}} || ~+[+~`[[b,b]],[[b,b]]`~+]+~ || No || Yes || Yes||
|| 2 || {{http://smodels.hephy.at/feyn/T2_feyn.png||height="150"}} || ~+[+~`[[jet]],[[jet]]`~+]+~ || No || Yes || Yes||
|| 3 || {{http://smodels.hephy.at/feyn/T1_feyn.png||height="150"}} || ~+[+~`[[jet,jet]],[[jet,jet]]`~+]+~ || No || Yes || Yes||
||||||||||||||||
||<:> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12024|SUS12024]]<<BR>>8 TeV<<BR>> 19.40 fb^-1^|| 4 || {{http://smodels.hephy.at/feyn/T1bbbb_feyn.png||height="150"}} || ~+[+~`[[b,b]],[[b,b]]`~+]+~ || No || Yes || No||
||||||||||||||||
||<:|3> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12028|SUS12028]]<<BR>>8 TeV<<BR>> 11.70 fb^-1^|| 5 || {{http://smodels.hephy.at/feyn/T1bbbb_feyn.png||height="150"}} || ~+[+~`[[b,b]],[[b,b]]`~+]+~ || No || Yes || No||
|| 6 || {{http://smodels.hephy.at/feyn/T2_feyn.png||height="150"}} || ~+[+~`[[jet]],[[jet]]`~+]+~ || No || Yes || Yes||
|| 7 || {{http://smodels.hephy.at/feyn/T1_feyn.png||height="150"}} || ~+[+~`[[jet,jet]],[[jet,jet]]`~+]+~ || No || Yes || No||
||||||||||||||||
||<:> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13004|SUS13004]]<<BR>>8 TeV<<BR>> 19.30 fb^-1^|| 8 || {{http://smodels.hephy.at/feyn/T1bbbb_feyn.png||height="150"}} || ~+[+~`[[b,b]],[[b,b]]`~+]+~ || No || Yes || Yes||
||||||||||||||||
||<:|2> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13012|SUS13012]]<<BR>>8 TeV<<BR>> 19.50 fb^-1^|| 9 || {{http://smodels.hephy.at/feyn/T2_feyn.png||height="150"}} || ~+[+~`[[jet]],[[jet]]`~+]+~ || No || ? || Yes||
|| 10 || {{http://smodels.hephy.at/feyn/T1_feyn.png||height="150"}} || ~+[+~`[[jet,jet]],[[jet,jet]]`~+]+~ || No || ? || Yes||
||||||||||||||||
||<:> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13013|SUS13013]]<<BR>>8 TeV<<BR>> 19.50 fb^-1^|| 11 || {{http://smodels.hephy.at/feyn/T5WW_feyn.png||height="150"}} || ~+[+~`[[jet,jet],[W]],[[jet,jet],[W]]`~+]+~ || No || No || Yes||
=== third generation ===
<<Anchor(CMSthirdgen)>>

||<#EEEEEE>'''Analysis''' ||<#EEEEEE>'''#''' ||<#EEEEEE>'''Topology''' ||<#EEEEEE>'''Constraint''' ||<#EEEEEE>'''Has Condition?''' ||<#EEEEEE>'''Data published in digital form?''' ||<#EEEEEE>'''Expected upper limits?''' ||
||||||||||||||||
||<:|2> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS11022|SUS11022]]<<BR>>7 TeV<<BR>> 4.98 fb^-1^|| 12 || {{http://smodels.hephy.at/feyn/T2tt_feyn.png||height="150"}} || ~+[+~`[[t]],[[t]]`~+]+~ || No || Yes || Yes||
|| 13 || {{http://smodels.hephy.at/feyn/T2bb_feyn.png||height="150"}} || ~+[+~`[[b]],[[b]]`~+]+~ || No || Yes || Yes||
||||||||||||||||
||<:|2> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12028|SUS12028]]<<BR>>8 TeV<<BR>> 11.70 fb^-1^|| 14 || {{http://smodels.hephy.at/feyn/T2tt_feyn.png||height="150"}} || ~+[+~`[[t]],[[t]]`~+]+~ || No || Yes || No||
|| 15 || {{http://smodels.hephy.at/feyn/T2bb_feyn.png||height="150"}} || ~+[+~`[[b]],[[b]]`~+]+~ || No || Yes || No||
||||||||||||||||
||<:> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13002|SUS13002]]<<BR>>8 TeV<<BR>> 19.50 fb^-1^|| 16 || {{http://smodels.hephy.at/feyn/T6ttWW_feyn.png||height="150"}} || ~+[+~`[[t+],[W-]],[[t-],[W+]]`~+]+~ || No || Yes || Yes||
||||||||||||||||
||<:> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13004|SUS13004]]<<BR>>8 TeV<<BR>> 19.30 fb^-1^|| 17 || {{http://smodels.hephy.at/feyn/T2tt_feyn.png||height="150"}} || ~+[+~`[[t]],[[t]]`~+]+~ || No || Yes || Yes||
||||||||||||||||
||<:|2> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13008|SUS13008]]<<BR>>8 TeV<<BR>> 19.50 fb^-1^|| 18 || {{http://smodels.hephy.at/feyn/T6ttWW_feyn.png||height="150"}} || ~+[+~`[[t],[W]],[[t],[W]]`~+]+~ || No || Yes || Yes||
|| 19 || {{http://smodels.hephy.at/feyn/T6bbZZ_feyn.png||height="150"}} || ~+[+~`[[b],[Z]],[[b],[Z]]`~+]+~ || No || Yes || Yes||
||||||||||||||||
||<:|2> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13011|SUS13011]]<<BR>>8 TeV<<BR>> 19.50 fb^-1^|| 20 || {{http://smodels.hephy.at/feyn/T2tt_feyn.png||height="150"}} || ~+[+~`[[t]],[[t]]`~+]+~ || No || Yes || No||
|| 21 || {{http://smodels.hephy.at/feyn/T6bbWW_feyn.png||height="150"}} || ~+[+~`[[b],[W]],[[b],[W]]`~+]+~ || No || Yes || Yes||
||||||||||||||||
||<:> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13013|SUS13013]]<<BR>>8 TeV<<BR>> 19.50 fb^-1^|| 22 || {{http://smodels.hephy.at/feyn/T6ttWW_feyn.png||height="150"}} || ~+[+~`[[t+],[W-]],[[t+],[W-]]]+[[[t-],[W+]],[[t-],[W+]]]+[[[t+],[W-]],[[t-],[W+]]`~+]+~ || No || No || Yes||
=== direct slepton production ===
<<Anchor(CMSdirectslep)>>

||<#EEEEEE>'''Analysis''' ||<#EEEEEE>'''#''' ||<#EEEEEE>'''Topology''' ||<#EEEEEE>'''Constraint''' ||<#EEEEEE>'''Has Condition?''' ||<#EEEEEE>'''Data published in digital form?''' ||<#EEEEEE>'''Expected upper limits?''' ||
||||||||||||||||
||<:> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12022|SUS12022]]<<BR>>8 TeV<<BR>> 9.20 fb^-1^|| 23 || {{http://smodels.hephy.at/feyn/TSlepSlep_feyn.png||height="150"}} || ~+[+~`[[l+]],[[l-]]`~+]+~ || Yes || Yes || No||
=== weakino production ===
<<Anchor(CMSeweakino)>>

||<#EEEEEE>'''Analysis''' ||<#EEEEEE>'''#''' ||<#EEEEEE>'''Topology''' ||<#EEEEEE>'''Constraint''' ||<#EEEEEE>'''Has Condition?''' ||<#EEEEEE>'''Data published in digital form?''' ||<#EEEEEE>'''Expected upper limits?''' ||
||||||||||||||||
||<:|5> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12022|SUS12022]]<<BR>>8 TeV<<BR>> 9.20 fb^-1^|| 24 || {{http://smodels.hephy.at/feyn/TChiWZ_feyn.png||height="150"}} || ~+[+~`[[W]],[[Z]]`~+]+~ || No || Yes || No||
|| 25 || {{http://smodels.hephy.at/feyn/TChiChipmStauStau_feyn.png||height="150"}} || ~+[+~`[[ta],[ta]],[[nu],[ta]]`~+]+~ || No || Yes || No||
|| 26 || {{http://smodels.hephy.at/feyn/TChiChipmSlepStau_feyn.png||height="150"}} || ~+[+~`[[L],[L]],[[nu],[ta]]`~+]+~ || Yes || Yes || Yes||
|| 27 || {{http://smodels.hephy.at/feyn/TChiChipmSlepL_feyn.png||height="150"}} || `2.*([[[L],[L]],[[L],[nu]]]+[[[L],[L]],[[nu],[L]]])` || Yes || Yes || Yes||
|| 28 || {{http://smodels.hephy.at/feyn/TChipChimSlepSnu_feyn.png||height="150"}} || ~+[+~`[[L-],[nu]],[[nu],[L+]]]+[[[L+],[nu]],[[nu],[L-]]]+[[[L+],[nu]],[[L-],[nu]]]+[[[nu],[L+]],[[nu],[L-]]`~+]+~ || Yes || Yes || No||
||||||||||||||||
||<:> [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13017|SUS13017]]<<BR>>8 TeV<<BR>> 19.50 fb^-1^|| 29 || {{http://smodels.hephy.at/feyn/TChiChipmHW_feyn.png||height="150"}} || ~+[+~`[[higgs]],[[W]]`~+]+~ || No || Yes || No||

== ATLAS ==
<<Anchor(ATLAS)>>
Section: [[#ATLAShadronic|hadronic production]], [[#ATLASthirdgen|third generation]], [[#ATLASdirectslep|direct slepton production]], [[#ATLASeweakino|weakino production]]

=== hadronic production ===
<<Anchor(ATLAShadronic)>>

||<#EEEEEE>'''Analysis''' ||<#EEEEEE>'''#''' ||<#EEEEEE>'''Topology''' ||<#EEEEEE>'''Constraint''' ||<#EEEEEE>'''Has Condition?''' ||<#EEEEEE>'''Data published in digital form?''' ||<#EEEEEE>'''Expected upper limits?''' ||
||||||||||||||||
||<:|2> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/|ATLAS CONF 2013 007]]<<BR>>8 TeV<<BR>> 20.70 fb^-1^|| 30 || {{http://smodels.hephy.at/feyn/T1tbtb_feyn.png||height="150"}} || ~+[+~`[[t,b]],[[t,b]]`~+]+~ || No || ? || No||
|| 31 || {{http://smodels.hephy.at/feyn/T5WW_feyn.png||height="150"}} || ~+[+~`[[jet,jet],[W]],[[jet,jet],[W]]`~+]+~ || No || ? || No||
||||||||||||||||
||<:|5> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/|ATLAS CONF 2013 047]]<<BR>>8 TeV<<BR>> 20.30 fb^-1^|| 32 || {{http://smodels.hephy.at/feyn/TGQ_feyn.png||height="150"}} || ~+[+~`[[jet,jet]],[[jet]]`~+]+~ || No || Yes || No||
|| 33 || {{http://smodels.hephy.at/feyn/T6WW_feyn.png||height="150"}} || ~+[+~`[[jet],[W]],[[jet],[W]]`~+]+~ || No || Yes || Yes||
|| 34 || {{http://smodels.hephy.at/feyn/T2_feyn.png||height="150"}} || ~+[+~`[[jet]],[[jet]]`~+]+~ || No || Yes || No||
|| 35 || {{http://smodels.hephy.at/feyn/T1_feyn.png||height="150"}} || ~+[+~`[[jet,jet]],[[jet,jet]]`~+]+~ || No || Yes || No||
|| 36 || {{http://smodels.hephy.at/feyn/T5WW_feyn.png||height="150"}} || ~+[+~`[[jet,jet],[W]],[[jet,jet],[W]]`~+]+~ || No || Yes || Yes||
||||||||||||||||
||<:|2> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-061/|ATLAS CONF 2013 061]]<<BR>>8 TeV<<BR>> 20.10 fb^-1^|| 37 || {{http://smodels.hephy.at/feyn/T1tbtb_feyn.png||height="150"}} || ~+[+~`[[t,b]],[[t,b]]`~+]+~ || No || ? || No||
|| 38 || {{http://smodels.hephy.at/feyn/T1bbbb_feyn.png||height="150"}} || ~+[+~`[[b,b]],[[b,b]]`~+]+~ || No || ? || No||
||||||||||||||||
||<:|2> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/|ATLAS CONF 2013 062]]<<BR>>8 TeV<<BR>> 20.00 fb^-1^|| 39 || {{http://smodels.hephy.at/feyn/T6WW_feyn.png||height="150"}} || ~+[+~`[[jet],[W]],[[jet],[W]]`~+]+~ || No || ? || Yes||
|| 40 || {{http://smodels.hephy.at/feyn/T5WW_feyn.png||height="150"}} || ~+[+~`[[jet,jet],[W]],[[jet,jet],[W]]`~+]+~ || No || ? || Yes||
||||||||||||||||
||<:|2> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-089/|ATLAS CONF 2013 089]]<<BR>>8 TeV<<BR>> 20.30 fb^-1^|| 41 || {{http://smodels.hephy.at/feyn/T6WW_feyn.png||height="150"}} || ~+[+~`[[jet],[W+]],[[jet],[W-]]`~+]+~ || No || ? || Yes||
|| 42 || {{http://smodels.hephy.at/feyn/T5WW_feyn.png||height="150"}} || ~+[+~`[[jet,jet],[W]],[[jet,jet],[W]]`~+]+~ || No || ? || Yes||
=== third generation ===
<<Anchor(ATLASthirdgen)>>

||<#EEEEEE>'''Analysis''' ||<#EEEEEE>'''#''' ||<#EEEEEE>'''Topology''' ||<#EEEEEE>'''Constraint''' ||<#EEEEEE>'''Has Condition?''' ||<#EEEEEE>'''Data published in digital form?''' ||<#EEEEEE>'''Expected upper limits?''' ||
||||||||||||||||
||<:|2> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2012-166/|ATLAS CONF 2012 166]]<<BR>>8 TeV<<BR>> 13.00 fb^-1^|| 43 || {{http://smodels.hephy.at/feyn/T2tt_feyn.png||height="150"}} || ~+[+~`[[t]],[[t]]`~+]+~ || No || ? || No||
|| 44 || {{http://smodels.hephy.at/feyn/T6bbWW_feyn.png||height="150"}} || ~+[+~`[[b],[W]],[[b],[W]]`~+]+~ || No || ? || Yes||
||||||||||||||||
||<:> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-001/|ATLAS CONF 2013 001]]<<BR>>8 TeV<<BR>> 12.80 fb^-1^|| 45 || {{http://smodels.hephy.at/feyn/T6bbWWoff_feyn.png||height="150"}} || ~+[+~`[[b],[L,nu]],[[b],[L,nu]]]+[[[b],[L,nu]],[[b],[jet,jet]]]+[[[b],[jet,jet]],[[b],[jet,jet]]`~+]+~ || No || ? || Yes||
||||||||||||||||
||<:> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/|ATLAS CONF 2013 007]]<<BR>>8 TeV<<BR>> 20.70 fb^-1^|| 46 || {{http://smodels.hephy.at/feyn/T6ttWW_feyn.png||height="150"}} || ~+[+~`[[t+],[W-]],[[t+],[W-]]]+[[[t-],[W+]],[[t-],[W+]]]+[[[t+],[W-]],[[t-],[W+]]`~+]+~ || No || ? || Yes||
||||||||||||||||
||<:> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-024/|ATLAS CONF 2013 024]]<<BR>>8 TeV<<BR>> 20.50 fb^-1^|| 47 || {{http://smodels.hephy.at/feyn/T2tt_feyn.png||height="150"}} || ~+[+~`[[t]],[[t]]`~+]+~ || No || ? || No||
||||||||||||||||
||<:> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-025/|ATLAS CONF 2013 025]]<<BR>>8 TeV<<BR>> 20.70 fb^-1^|| 48 || {{http://smodels.hephy.at/feyn/T6ttZZ_feyn.png||height="150"}} || ~+[+~`[[Z],[t]],[[Z],[t]]`~+]+~ || No || ? || No||
||||||||||||||||
||<:|2> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-037/|ATLAS CONF 2013 037]]<<BR>>8 TeV<<BR>> 20.70 fb^-1^|| 49 || {{http://smodels.hephy.at/feyn/T2tt_feyn.png||height="150"}} || ~+[+~`[[t]],[[t]]`~+]+~ || No || ? || No||
|| 50 || {{http://smodels.hephy.at/feyn/T6bbWW_feyn.png||height="150"}} || ~+[+~`[[b],[W]],[[b],[W]]`~+]+~ || No || ? || Yes||
||||||||||||||||
||<:|2> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-048/|ATLAS CONF 2013 048]]<<BR>>8 TeV<<BR>> 20.30 fb^-1^|| 51 || {{http://smodels.hephy.at/feyn/T2bbWW_feyn.png||height="150"}} || ~+[+~`[[b,W+]],[[b,W-]]`~+]+~ || No || Yes || No||
|| 52 || {{http://smodels.hephy.at/feyn/T6bbWW_feyn.png||height="150"}} || ~+[+~`[[b],[W+]],[[b],[W-]]`~+]+~ || No || Yes || Yes||
||||||||||||||||
||<:> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-053/|ATLAS CONF 2013 053]]<<BR>>8 TeV<<BR>> 20.10 fb^-1^|| 53 || {{http://smodels.hephy.at/feyn/T2bb_feyn.png||height="150"}} || ~+[+~`[[b]],[[b]]`~+]+~ || No || ? || No||
||||||||||||||||
||<:> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/|ATLAS CONF 2013 062]]<<BR>>8 TeV<<BR>> 20.00 fb^-1^|| 54 || {{http://smodels.hephy.at/feyn/T6bbWWoff_feyn.png||height="150"}} || ~+[+~`[[b],[L,nu]],[[b],[L,nu]]]+[[[b],[L,nu]],[[b],[jet,jet]]]+[[[b],[jet,jet]],[[b],[jet,jet]]`~+]+~ || No || ? || Yes||
||||||||||||||||
||<:|2> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-065/|ATLAS CONF 2013 065]]<<BR>>8 TeV<<BR>> 20.30 fb^-1^|| 55 || {{http://smodels.hephy.at/feyn/T2tt_feyn.png||height="150"}} || ~+[+~`[[t+]],[[t-]]`~+]+~ || No || Yes || No||
|| 56 || {{http://smodels.hephy.at/feyn/T6bbWW_feyn.png||height="150"}} || ~+[+~`[[b],[W+]],[[b],[W-]]`~+]+~ || No || Yes || No||
||||||||||||||||
||<:|3> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-05/|SUSY 2013 05]]<<BR>>8 TeV<<BR>> 20.10 fb^-1^|| 57 || {{http://smodels.hephy.at/feyn/T6bbWWon_feyn.png||height="150"}} || ~+[+~`[[b],[W]],[[b],[W]]`~+]+~ || No || ? || No||
|| 58 || {{http://smodels.hephy.at/feyn/T6bbWWoff_feyn.png||height="150"}} || ~+[+~`[[b],[L,nu]],[[b],[L,nu]]]+[[[b],[L,nu]],[[b],[jet,jet]]]+[[[b],[jet,jet]],[[b],[jet,jet]]`~+]+~ || No || ? || Yes||
|| 59 || {{http://smodels.hephy.at/feyn/T2bb_feyn.png||height="150"}} || ~+[+~`[[b]],[[b]]`~+]+~ || No || ? || No||
=== direct slepton production ===
<<Anchor(ATLASdirectslep)>>

||<#EEEEEE>'''Analysis''' ||<#EEEEEE>'''#''' ||<#EEEEEE>'''Topology''' ||<#EEEEEE>'''Constraint''' ||<#EEEEEE>'''Has Condition?''' ||<#EEEEEE>'''Data published in digital form?''' ||<#EEEEEE>'''Expected upper limits?''' ||
||||||||||||||||
||<:> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-049/|ATLAS CONF 2013 049]]<<BR>>8 TeV<<BR>> 20.30 fb^-1^|| 60 || {{http://smodels.hephy.at/feyn/TSlepSlep_feyn.png||height="150"}} || ~+[+~`[[e+]],[[e-]]]+[[[mu+]],[[mu-]]`~+]+~ || Yes || Yes || No||
=== weakino production ===
<<Anchor(ATLASeweakino)>>

||<#EEEEEE>'''Analysis''' ||<#EEEEEE>'''#''' ||<#EEEEEE>'''Topology''' ||<#EEEEEE>'''Constraint''' ||<#EEEEEE>'''Has Condition?''' ||<#EEEEEE>'''Data published in digital form?''' ||<#EEEEEE>'''Expected upper limits?''' ||
||||||||||||||||
||<:|2> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-028/|ATLAS CONF 2013 028]]<<BR>>8 TeV<<BR>> 20.70 fb^-1^|| 61 || {{http://smodels.hephy.at/feyn/TChiChipmStauL_feyn.png||height="150"}} || `2.*([[[nu],[ta]],[[ta+],[ta-]]]+[[[ta],[nu]],[[ta+],[ta-]]]+[[[nu],[ta]],[[ta-],[ta+]]]+[[[ta],[nu]],[[ta-],[ta+]]])` || Yes || ? || No||
|| 62 || {{http://smodels.hephy.at/feyn/TChipChimStauSnu_feyn.png||height="150"}} || ~+[+~`[[ta-],[nu]],[[nu],[ta+]]]+[[[ta+],[nu]],[[nu],[ta-]]]+[[[ta+],[nu]],[[ta-],[nu]]]+[[[nu],[ta+]],[[nu],[ta-]]`~+]+~ || Yes || ? || No||
||||||||||||||||
||<:|3> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-035/|ATLAS CONF 2013 035]]<<BR>>8 TeV<<BR>> 20.70 fb^-1^|| 63 || {{http://smodels.hephy.at/feyn/TChiWZoff_feyn.png||height="150"}} || `71.*([[[mu+,mu-]],[[l,nu]]]+[[[e+,e-]],[[l,nu]]])` || Yes || ? || No||
|| 64 || {{http://smodels.hephy.at/feyn/TChiWZon_feyn.png||height="150"}} || ~+[+~`[[W]],[[Z]]`~+]+~ || No || ? || No||
|| 65 || {{http://smodels.hephy.at/feyn/TChiChipmSlepL_feyn.png||height="150"}} || `2.*([[[L],[L]],[[L],[nu]]]+[[[L],[L]],[[nu],[L]]])` || Yes || ? || No||
||||||||||||||||
||<:> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-036/|ATLAS CONF 2013 036]]<<BR>>8 TeV<<BR>> 20.70 fb^-1^|| 66 || {{http://smodels.hephy.at/feyn/TChiChiSlepSlep_feyn.png||height="150"}} || ~+[+~`[[l+],[l-]],[[l+],[l-]]]+[[[l-],[l+]],[[l-],[l+]]]+[[[l+],[l-]],[[l-],[l+]]`~+]+~ || Yes || ? || Yes||
||||||||||||||||
||<:> [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-093/|ATLAS CONF 2013 093]]<<BR>>8 TeV<<BR>> 20.30 fb^-1^|| 67 || {{http://smodels.hephy.at/feyn/TChiChipmHW_feyn.png||height="150"}} || ~+[+~`[[higgs]],[[W]]`~+]+~ || No || Yes || No||
