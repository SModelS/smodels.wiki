#acl +DeveloperGroup:read,write,revert -All:write,read Default
<<LockedPage()>>

== Reproduced Validation Tests using refactored version of SmodelS ==
=== ATLAS ===
||'''Analysis  <<BR>>  (√s,lum)''' ||'''Tx''' ||'''Official Data? <<BR>> (yes/no)''' ||'''plot''' ||'''comment''' ||'''Status''' ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-035|ATLAS-CONF-2013-035]] <<BR>> (trileptons, 8 TeV, 20.7/fb) ||[[SmsDictionary#TChiWZ|TChiWZoff]] ||yes ||done with 10000 events <<BR>> [[attachment:TChiWZoffAtlasNLO.png|LO * 1.2]] ||[[attachment:TChiWZoffAtlasComparisonLOref.png|compare LO-CMS reference]] <<BR>> Comparison looks really good. || ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-035|ATLAS-CONF-2013-035]] <<BR>> (trileptons, 8 TeV, 20.7/fb) ||[[SmsDictionary#TChiWZ|TChiWZ]] ||yes ||done with 10000 events <<BR>> [[attachment:TChiWZonAtlasNLO.png|LO * 1.2]] ||[[attachment:TChiWZonAtlasComparisonNLOref.png|compare NLO-CMS reference]] <<BR>> Comparison looks really good. || ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047|ATLAS-CONF-2013-047]] <<BR>> (jets, 8TeV, 20.3/fb) ||[[SmsDictionary#T2|T2]] ||yes ||done with 10000 events <<BR>> [[attachment:T2AtlasNLL.png|NLL]], <<BR>> [[attachment:T2AtlasLO.png|LO]] ||[[attachment:T2AtlasComparisonLONLL.png|compare NLL-LO]], <<BR>> [[attachment:T2AtlasComparisonNLLref.png|compare NLL-CMS reference]], <<BR>> Comparison looks really good. Plots ok. || ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047|ATLAS-CONF-2013-047]] <<BR>> (jets, 8TeV, 20.3/fb) ||[[SmsDictionary#T5WW|T5WW]] ||yes ||[[attachment:T5WWAtlasNLL.png|NLL with x=0.50]]<<BR>>[[attachment:T5WW070AtlasNLL.png|NLL with x=0.70]] ||looks good (very similar to old version) || ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047|ATLAS-CONF-2013-047]] <<BR>> (jets, 8TeV, 20.3/fb) ||[[SmsDictionary#TGQ|TGQ]] ||yes ||done with 10000 events <<BR>> [[attachment:TGQAtlasNLLgq.png|NLL]]  <<BR>> [[attachment:TGQAtlasNLLall.png|NLL(ALL)]] ||NLL(All) includes sqsq + sqsg + sgsg || ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-049|ATLAS-CONF-2013-049]] <<BR>> (OS leptons, 8TeV, 20.3/fb) ||[[SmsDictionary#TSlepSlep|TSlepSlep]] ||yes ||done with 10000 events <<BR>> [[attachment:TSlepSlepAtlasNLO.png|LO * 1.2]] ||looks good || ||
||[[http://arxiv.org/abs/1308.2631|SUSY-2013-05]] <<BR>> (8TeV, 20.1/fb ) ||[[SmsDictionary#T6bbWWoff|T6bbWWoff]] ||no ||done with 10000 events <<BR>> [[attachment:T6bbWWoffD005AtlasNLL.png|NLL with D=005GeV]]<<BR>>[[attachment:T6bbWWoffD017AtlasNLL.png|NLL with D=017GeV]] ||looks good (very similar to old version) || ||


=== CMS ===
||'''Analysis  <<BR>>  (√s,lum)''' ||'''Tx''' ||'''Official Data? <<BR>> (yes/no)''' ||'''plot''' ||'''comment''' ||'''Status''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13011|SUS-13-011]] <<BR>> (direct stop: l+jets+MET, 8 TeV, 19.5/fb) ||[[SmsDictionary#T2tt|T2tt]] ||yes ||done with 10000 events <<BR>> [[attachment:T2ttSUS13011NLL.png|NLL]] ||[[attachment:T2ttComparisonLONLL.png|compare NLL-LO]], <<BR>> [[attachment:T2ttComparisonNLLref.png|compare NLL-CMS reference]], <<BR>> looks quite good, what's wrong with the comparison? || ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13011|SUS-13-011]] <<BR>> (direct stop: l+jets+MET, 8 TeV, 19.5/fb) ||[[SmsDictionary#T6bbWW|T6bbWW]] ||yes ||done with 10000 events <<BR>> [[attachment:T6bbWWSUS13011NLL.png|NLL]] <<BR>> [[attachment:T6bb037WWSUS13011NLL.png|NLL with x = 0.37]] ||quite good || ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13012|SUS-13-012]] <<BR>> (RA2, 8 TeV, 19.5/fb) ||[[SmsDictionary#T2|T2]] ||yes ||done with 10000 events <<BR>> [[attachment:T2SUS13012NLL.png|NLL]], <<BR>> [[attachment:T2SUS13012LO.png|LO]] ||[[attachment:T2ComparisonLONLL.png|compare NLL-LO]], <<BR>> [[attachment:T2ComparisonNLLref.png|compare NLL-CMS reference]], <<BR>> looks good || ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13007|SUS-13-007]] <<BR>>(l+jets+b's, 8 TeV, 19.3/fb) ||[[SmsDictionary#T1tttt|T1tttt]] ||yes ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13007NLL.png|NLL]], <<BR>> [[attachment:T1ttttSUS13007LO.png|LO]] ||[[attachment:T1tttt13007ComparisonLONLL.png|compare NLL-LO]], <<BR>> [[attachment:T1tttt13007ComparisonNLLref.png|compare NLL-CMS reference]], <<BR>> Not so bad, but problems with high gluino masses? || ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13006|SUS-13-006]] <<BR>> (weakinos, 8 TeV, 19.5/fb) ||[[SmsDictionary#TChiChipmSlepStau|TChiChipmSlepStau]] ||yes ||done with 10000 events <<BR>> [[attachment:TChiChipmSlepStau095SUS13006LO.png|LO with x=0.95]] <<BR>> [[attachment:TChiChipmSlepStau095SUS13006NLO.png|LO * 1.2 with x=0.95]] <<BR>> [[attachment:TChiChipmSlepStau060SUS13006LO.png|LO with x=0.60]] <<BR>> [[attachment:TChiChipmSlepStau060SUS13006NLO.png|LO * 1.2 with x=0.60]] ||LO seems to be better than LO*1.2 for x=0.95. Both LO*1.2 exceed the official line for high mother masses. || ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13006|SUS-13-006]] <<BR>> (weakinos, 8 TeV, 19.5/fb) ||[[SmsDictionary#TChiChipmSlepL|TChiChipmSlepL]] ||yes ||done with 10000 events <<BR>> [[attachment:TChiChipmSlepLSUS13006NLO.png|LO * 1.2 with x=0.5]] <<BR>> [[attachment:TChiChipmSlepL025SUS13006NLO.png|LO * 1.2 with x=0.25]] <<BR>> new NVU-mixing matrices: <<BR>> [[attachment:TChiChipmSlepLSUS13006NLO_new.png|LO * 1.2 with x=0.5]] <<BR>> [[attachment:TChiChipmSlepL025SUS13006NLO_new.png|LO * 1.2 with x=0.25]] ||why is x=0.25 so close to x=0.05? || ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13008|SUS-13-008]] <<BR>> (8 TeV, 19.5/fb) ||[[SmsDictionary#T1tttt|T1tttt]] ||yes ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13008NLL.png|NLL]], <<BR>> [[attachment:T1ttttSUS13008LO.png|LO]] ||[[attachment:T1tttt13008ComparisonLONLL.png|compare NLL-LO]], <<BR>> [[attachment:T1tttt13008ComparisonNLLref.png|compare NLL-CMS reference]] <<BR>> Not so bad. Official data only for M(gluino) > 600 GeV. || ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13008|SUS-13-008]] <<BR>> (8 TeV, 19.5/fb) ||[[SmsDictionary#T6ttWW|T6ttWW]] ||yes ||done with 10000 events <<BR>> [[attachment:T6ttWWx166SUS13008NLL.png|NLL with mLSP/mC1=0.6]] <<BR>> [[attachment:T6ttWWLSP050SUS13008NLL.png|NLL with mLSP=50 GeV]] || || ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13006|SUS-13-006]] <<BR>> (8 TeV, 19.5/fb) ||[[SmsDictionary#TChiWZ|TChiWZoff]] ||yes ||done with 10000 events <<BR>> [[attachment:TChiWZoffSUS13006NLO.png|LO * 1.2]] ||looks good || ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13006|SUS-13-006]] <<BR>> (8 TeV, 19.5/fb) ||[[SmsDictionary#TChiWZ|TChiWZon]] ||yes ||done with 10000 events <<BR>> [[attachment:TChiWZonSUS13006NLO.png|LO * 1.2]] ||looks quite good || ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12028|SUS-12-028]]<<BR>> (jets+MET, 8 TeV, 11.7/fb) ||[[SmsDictionary#T1|T1]] ||yes ||done with 10000 events <<BR>> [[attachment:T1SUS12028NLL.png|NLL]], <<BR>> [[attachment:T1SUS12028LO.png|LO]] ||[[attachment:T1ComparisonLONLL.png|compare NLL-LO]], <<BR>> [[attachment:T1ComparisonNLLref.png|compare NLL-CMS reference]], <<BR>> comparison really good || ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12028|SUS-12-028]]<<BR>> (jets+MET, 8 TeV, 11.7/fb) ||[[SmsDictionary#T1tttt|T1tttt]] ||yes ||done with 10000 events <<BR>> [[attachment:T1ttttSUS12028NLL.png|NLL]], <<BR>> [[attachment:T1ttttSUS12028LO.png|LO]] ||[[attachment:T1tttt12028ComparisonLONLL.png|compare NLL-LO]], <<BR>> [[attachment:T1tttt12028ComparisonNLLref.png|compare NLL-CMS reference]] <<BR>> smodels slightly exceeds official exclusionline, can bee seen also in the comparison for high mother masses || ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12028|SUS-12-028]]<<BR>> (jets+MET, 8 TeV, 11.7/fb) ||[[SmsDictionary#T2bb|T2bb]] ||yes ||done with 10000 events <<BR>> [[attachment:T2bbSUS12028NLL.png|NLL]], <<BR>> [[attachment:T2bbSUS12028LO.png|LO]] ||[[attachment:T2bbComparisonLONLL.png|compare NLL-LO]], <<BR>> [[attachment:T2bbComparisonNLLref.png|compare NLL-CMS reference]] <<BR>> looks quite good. What's with the comparison? || ||


----------

== New Validation Tests using develop version of SmodelS ==
=== T1 ===
([[SmsDictionary#T1|T1]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13012|SUS-13-012]] <<BR>> (RA2, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T1SUS13012new.png|NLL]] ||OK ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12028|SUS-12-028]] <<BR>> (\alpha_{T}, 8.0 TeV, 11.70/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1SUS12028new.png|NLL]] ||looks quite good <<BR>> (see also above) ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13019|SUS-13-019]] <<BR>> (M_{T2}, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T1SUS13019new.png|NLL]] ||looks quite OK ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/|ATLAS-CONF-2013-047]] <<BR>> (ATLAS hadronic TGQ, 8.0 TeV, 20.30/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ATLAS_CONF_2013_047new.png|NLL]] ||no official exclusion line available ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS11022|SUS-11-022]] <<BR>> (\alpha_{T}, 7.0 TeV, 4.98/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1SUS11022new.png|NLL]] ||quite good <<BR>>  -> check getEnvelope for high M(mother) ||
||[[http://arxiv.org/abs/1207.1798|SUS-12-002]] <<BR>> (None, 7.0 TeV, 4.73/fb) ||not available ||NO | NO ||not available ||not yet done <<BR>> -> no experimental result! <<BR>> -> check database entry! ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12011|SUS-12-011]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||not available ||YES | NO ||not available ||not yet done <<BR>> -> no experimental result! <<BR>> -> check database entry! ||




=== T1tttt ===
([[SmsDictionary#T1tttt|T1tttt]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||




----
/!\ '''Edit conflict - other version:'''

----

----
/!\ '''Edit conflict - other version:'''

----

----
/!\ '''Edit conflict - other version:'''

----

----
/!\ '''Edit conflict - your version:'''

----

----
/!\ '''End of edit conflict'''

----
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12026|SUS-12-026]] <<BR>> (multileptons, 8.0 TeV, 9.20/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS12026new.png|NLL]] ||we don't have limits for M(mother) < 600GeV <<BR>> -> Removed additional points von exclusionLine ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13012|SUS-13-012]] <<BR>> (RA2, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13012new.png|NLL]] ||splitted into on/off-region <<BR>> constraint for T1ttttoff=? ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12024|SUS-12-024]] <<BR>> (\slash{E}_{T}+b, 8.0 TeV, 19.40/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS12024new.png|NLL]] ||splitted into on/off-region <<BR>> constraint for T1ttttoff=? ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13004|SUS-13-004]] <<BR>> (razor (R^{2} and M_{T}), 8.0 TeV, 19.30/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13004new.png|NLL]] ||splitted into on/off-region <<BR>> constraint for T1ttttoff=? ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12029|SUS-12-017]] <<BR>> (None, 8.0 TeV, 10.50/fb) ||(None, None)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:T1ttttSUS12017new.png|NLL]] ||not yet done -> no constraints! ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12028|SUS-12-028]] <<BR>> (\alpha_{T}, 8.0 TeV, 11.70/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS12028new.png|NLL]] ||looks quite good <<BR>> (see also above) ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13007|SUS-13-007]] <<BR>> (e/\mu DP, 8.0 TeV, 19.30/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13007new.png|NLL]] ||splitted into on/off-region <<BR>> constraint for T1ttttoff=? ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13002|SUS-13-002]] <<BR>> (multilepton, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13002new.png|NLL]] ||we don't have limits for M(mother) < 700GeV <<BR>>  -><<BR>> -> Removed additional points von exclusionLine ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13008|SUS-13-008]] <<BR>> (None, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13008new.png|NLL]] ||-> Removed additional points von exclusionLine ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13013|SUS-13-013]] <<BR>> (None, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13013new.png|NLL]] ||splitted into on/off-region <<BR>> constraint for T1ttttoff=? ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13016|SUS-13-016]] <<BR>> (OS + b, 8.0 TeV, 19.70/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13016new.png|NLL]] ||splitted into on/off-region <<BR>> constraint for T1ttttoff=? ||
||[[https://twiki.cern.ch/twiki/bin/viewauth/CMS/PhysicsResultsSUS14011|SUS-14-011]] <<BR>> (razor, 8.0 TeV, 19.70/fb) ||(None, None)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:T1ttttSUS14011new.png|NLL]] ||Anlysis completly new included in database <<BR>> has to be checked ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13019|SUS-13-019]] <<BR>> (M_{T2}, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13019new.png|NLL]] ||splitted into on/off-region <<BR>> constraint for T1ttttoff=? ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2012-105/|ATLAS-CONF-2012-105]] <<BR>> (ATLAS SS, 8.0 TeV, 5.80/fb) ||(None, None)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T1ttttATLAS_CONF_2012_105new.png|NLL]] ||really good ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/|ATLAS-CONF-2013-007]] <<BR>> (ATLAS SS+b, 8.0 TeV, 20.70 fb-1/fb) ||(None, None)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T1ttttATLAS_CONF_2013_007new.png|NLL]] ||nice ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-061/|ATLAS-CONF-2013-061]] <<BR>> (ATLAS \geq 3 b, 8.0 TeV, 20.10 fb-1/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttATLAS_CONF_2013_061new.png|NLL]] ||no official exclusion line available <<BR>> digitized exclusionLine by hand ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-04/|SUSY-2013-04]] <<BR>> (ATLAS \ge 7 jets, 8.0 TeV, 20.30/fb) ||(None, None)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUSY_2013_04new.png|NLL]] ||no official limits, sms.py digitized by hand <<BR>> -> mass region much smaller than what they used to derive the exclusion line ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/|SUSY-2013-09]] <<BR>> (ATLAS SS+b, 8.0 TeV, 20.30/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T1ttttSUSY_2013_09new.png|NLL]] ||Anlysis completly new included in database <<BR>> has to be checked <<BR>> digitized exclusionLines by hand ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsEXO11045SUS11013,|SUS-11-013]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||not available ||NO | NO ||not available ||no Axes, no constraint... <<BR>> convert.py do not work --> I do not know what to do ||
||[[http://arxiv.org/abs/1207.1798|SUS-12-002]] <<BR>> (None, 7.0 TeV, 4.73/fb) ||not available ||NO | NO ||not available ||<#FF0000 style="color;text-align:center">edit axes, constriants.... to info.txt --> please check (SUS12002b) ||




----
/!\ '''Edit conflict - other version:'''

----

----
/!\ '''Edit conflict - your version:'''

----

----
/!\ '''End of edit conflict'''

----

----
/!\ '''Edit conflict - other version:'''

----
----
/!\ '''Edit conflict - your version:'''

----
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12026|SUS-12-026]] <<BR>> (multileptons, 8.0 TeV, 9.20/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS12026new.png|NLL]] ||we don't have limits for M(mother) < 600GeV <<BR>> -> Removed additional points von exclusionLine ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13012|SUS-13-012]] <<BR>> (RA2, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13012new.png|NLL]] ||splitted into on/off-region <<BR>> constraint for T1ttttoff=? ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12024|SUS-12-024]] <<BR>> (\slash{E}_{T}+b, 8.0 TeV, 19.40/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS12024new.png|NLL]] ||splitted into on/off-region <<BR>> constraint for T1ttttoff=? ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13004|SUS-13-004]] <<BR>> (razor (R^{2} and M_{T}), 8.0 TeV, 19.30/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13004new.png|NLL]] ||splitted into on/off-region <<BR>> constraint for T1ttttoff=? ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12029|SUS-12-017]] <<BR>> (None, 8.0 TeV, 10.50/fb) ||(None, None)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:T1ttttSUS12017new.png|NLL]] ||not yet done -> no constraints! ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12028|SUS-12-028]] <<BR>> (\alpha_{T}, 8.0 TeV, 11.70/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS12028new.png|NLL]] ||looks quite good <<BR>> (see also above) ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13007|SUS-13-007]] <<BR>> (e/\mu DP, 8.0 TeV, 19.30/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13007new.png|NLL]] ||splitted into on/off-region <<BR>> constraint for T1ttttoff=? ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13002|SUS-13-002]] <<BR>> (multilepton, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13002new.png|NLL]] ||we don't have limits for M(mother) < 700GeV <<BR>>  -><<BR>> -> Removed additional points von exclusionLine ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13008|SUS-13-008]] <<BR>> (None, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13008new.png|NLL]] ||-> Removed additional points von exclusionLine ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13013|SUS-13-013]] <<BR>> (None, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13013new.png|NLL]] ||splitted into on/off-region <<BR>> constraint for T1ttttoff=? ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13016|SUS-13-016]] <<BR>> (OS + b, 8.0 TeV, 19.70/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13016new.png|NLL]] ||splitted into on/off-region <<BR>> constraint for T1ttttoff=? ||
||[[https://twiki.cern.ch/twiki/bin/viewauth/CMS/PhysicsResultsSUS14011|SUS-14-011]] <<BR>> (razor, 8.0 TeV, 19.70/fb) ||(None, None)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:T1ttttSUS14011new.png|NLL]] ||Anlysis completly new included in database <<BR>> has to be checked ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13019|SUS-13-019]] <<BR>> (M_{T2}, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13019new.png|NLL]] ||splitted into on/off-region <<BR>> constraint for T1ttttoff=? ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2012-105/|ATLAS-CONF-2012-105]] <<BR>> (ATLAS SS, 8.0 TeV, 5.80/fb) ||(None, None)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T1ttttATLAS_CONF_2012_105new.png|NLL]] ||really good ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/|ATLAS-CONF-2013-007]] <<BR>> (ATLAS SS+b, 8.0 TeV, 20.70 fb-1/fb) ||(None, None)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T1ttttATLAS_CONF_2013_007new.png|NLL]] ||nice ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-061/|ATLAS-CONF-2013-061]] <<BR>> (ATLAS \geq 3 b, 8.0 TeV, 20.10 fb-1/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttATLAS_CONF_2013_061new.png|NLL]] ||no official exclusion line available <<BR>> digitized exclusionLine by hand ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-04/|SUSY-2013-04]] <<BR>> (ATLAS \ge 7 jets, 8.0 TeV, 20.30/fb) ||(None, None)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUSY_2013_04new.png|NLL]] ||no official limits, sms.py digitized by hand <<BR>> -> mass region much smaller than what they used to derive the exclusion line ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/|SUSY-2013-09]] <<BR>> (ATLAS SS+b, 8.0 TeV, 20.30/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T1ttttSUSY_2013_09new.png|NLL]] ||Anlysis completly new included in database <<BR>> has to be checked <<BR>> digitized exclusionLines by hand ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsEXO11045SUS11013,|SUS-11-013]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||not available ||NO | NO ||not available ||no Axes, no constraint... <<BR>> convert.py do not work --> I do not know what to do ||
||[[http://arxiv.org/abs/1207.1798|SUS-12-002]] <<BR>> (None, 7.0 TeV, 4.73/fb) ||not available ||NO | NO ||not available ||edit axes, constriants.... to info.txt --> please check (SUS12002b)</b> ||




----
/!\ '''Edit conflict - your version:'''

----
----
/!\ '''Edit conflict - your version:'''

----
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12026|SUS-12-026]] <<BR>> (multileptons, 8.0 TeV, 9.20/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS12026new.png|NLL]] ||we don't have limits for M(mother) < 600GeV <<BR>> -> Removed additional points von exclusionLine ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13012|SUS-13-012]] <<BR>> (RA2, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13012new.png|NLL]] ||splitted into on/off-region <<BR>> constraint for T1ttttoff=? ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12024|SUS-12-024]] <<BR>> (\slash{E}_{T}+b, 8.0 TeV, 19.40/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS12024new.png|NLL]] ||splitted into on/off-region <<BR>> constraint for T1ttttoff=? ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13004|SUS-13-004]] <<BR>> (razor (R^{2} and M_{T}), 8.0 TeV, 19.30/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13004new.png|NLL]] ||splitted into on/off-region <<BR>> constraint for T1ttttoff=? ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12029|SUS-12-017]] <<BR>> (None, 8.0 TeV, 10.50/fb) ||(None, None)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:T1ttttSUS12017new.png|NLL]] ||not yet done -> no constraints! ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12028|SUS-12-028]] <<BR>> (\alpha_{T}, 8.0 TeV, 11.70/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS12028new.png|NLL]] ||looks quite good <<BR>> (see also above) ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13007|SUS-13-007]] <<BR>> (e/\mu DP, 8.0 TeV, 19.30/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13007new.png|NLL]] ||splitted into on/off-region <<BR>> constraint for T1ttttoff=? ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13002|SUS-13-002]] <<BR>> (multilepton, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13002new.png|NLL]] ||we don't have limits for M(mother) < 700GeV <<BR>>  -><<BR>> -> Removed additional points von exclusionLine ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13008|SUS-13-008]] <<BR>> (None, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13008new.png|NLL]] ||-> Removed additional points von exclusionLine ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13013|SUS-13-013]] <<BR>> (None, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13013new.png|NLL]] ||splitted into on/off-region <<BR>> constraint for T1ttttoff=? ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13016|SUS-13-016]] <<BR>> (OS + b, 8.0 TeV, 19.70/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13016new.png|NLL]] ||splitted into on/off-region <<BR>> constraint for T1ttttoff=? ||
||[[https://twiki.cern.ch/twiki/bin/viewauth/CMS/PhysicsResultsSUS14011|SUS-14-011]] <<BR>> (razor, 8.0 TeV, 19.70/fb) ||(None, None)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:T1ttttSUS14011new.png|NLL]] ||Anlysis completly new included in database <<BR>> has to be checked ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13019|SUS-13-019]] <<BR>> (M_{T2}, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13019new.png|NLL]] ||splitted into on/off-region <<BR>> constraint for T1ttttoff=? ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2012-105/|ATLAS-CONF-2012-105]] <<BR>> (ATLAS SS, 8.0 TeV, 5.80/fb) ||(None, None)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T1ttttATLAS_CONF_2012_105new.png|NLL]] ||really good ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/|ATLAS-CONF-2013-007]] <<BR>> (ATLAS SS+b, 8.0 TeV, 20.70 fb-1/fb) ||(None, None)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T1ttttATLAS_CONF_2013_007new.png|NLL]] ||nice ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-061/|ATLAS-CONF-2013-061]] <<BR>> (ATLAS \geq 3 b, 8.0 TeV, 20.10 fb-1/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttATLAS_CONF_2013_061new.png|NLL]] ||no official exclusion line available <<BR>> digitized exclusionLine by hand ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-04/|SUSY-2013-04]] <<BR>> (ATLAS \ge 7 jets, 8.0 TeV, 20.30/fb) ||(None, None)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUSY_2013_04new.png|NLL]] ||no official limits, sms.py digitized by hand <<BR>> -> mass region much smaller than what they used to derive the exclusion line ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/|SUSY-2013-09]] <<BR>> (ATLAS SS+b, 8.0 TeV, 20.30/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T1ttttSUSY_2013_09new.png|NLL]] ||Anlysis completly new included in database <<BR>> has to be checked <<BR>> digitized exclusionLines by hand ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsEXO11045SUS11013,|SUS-11-013]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||not available ||NO | NO ||not available ||no Axes, no constraint... <<BR>> convert.py do not work --> I do not know what to do ||
||[[http://arxiv.org/abs/1207.1798|SUS-12-002]] <<BR>> (None, 7.0 TeV, 4.73/fb) ||not available ||NO | NO ||not available ||edit axes, constriants.... to info.txt --> please check (SUS12002b)</b> ||




----
/!\ '''End of edit conflict'''

----

----
/!\ '''Edit conflict - other version:'''

----
----
/!\ '''End of edit conflict'''

----
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS11022|SUS-11-022]] <<BR>> (\alpha_{T}, 7.0 TeV, 4.98/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS11022new.png|NLL]] ||not yet done <<BR>>  -> slha files with 7TeV not yet available ||




----
/!\ '''Edit conflict - your version:'''

----
----
/!\ '''End of edit conflict'''

----
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS11022|SUS-11-022]] <<BR>> (\alpha_{T}, 7.0 TeV, 4.98/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS11022new.png|NLL]] ||not yet done <<BR>>  -> slha files with 7TeV not yet available ||




----
/!\ '''End of edit conflict'''

----

----
/!\ '''Edit conflict - other version:'''

----
=== T2 ===
([[SmsDictionary#T2|T2]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13012|SUS-13-012]] <<BR>> (RA2, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T2SUS13012new.png|NLL]] ||OK <<BR>> (see above) ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12028|SUS-12-028]] <<BR>> (\alpha_{T}, 8.0 TeV, 11.70/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2SUS12028new.png|NLL]] ||OK ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13019|SUS-13-019]] <<BR>> (M_{T2}, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T2SUS13019new.png|NLL]] ||exceeds official line ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/|ATLAS-CONF-2013-047]] <<BR>> (ATLAS hadronic TGQ, 8.0 TeV, 20.30/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2ATLAS_CONF_2013_047new.png|NLL]] ||not good <<BR>> -> official data is not good, so it's OK ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12005|SUS-12-005 SUS-11-024]] <<BR>> (None, 7.0 TeV, 4.70/fb) ||not available ||YES | NO ||not available ||not yet done <<BR>> -> no experimental result! <<BR>> -> check database entry! ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS11022|SUS-11-022]] <<BR>> (\alpha_{T}, 7.0 TeV, 4.98/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2SUS11022new.png|NLL]] ||<<BR>>  -> slha files with 7TeV not yet available ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12011|SUS-12-011]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||not available ||YES | NO ||not available ||not yet done <<BR>> -> no experimental result! <<BR>> -> check database entry! ||




----
/!\ '''Edit conflict - your version:'''

----
=== T2 ===
([[SmsDictionary#T2|T2]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13012|SUS-13-012]] <<BR>> (RA2, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T2SUS13012new.png|NLL]] ||OK <<BR>> (see above) ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12028|SUS-12-028]] <<BR>> (\alpha_{T}, 8.0 TeV, 11.70/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2SUS12028new.png|NLL]] ||OK ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13019|SUS-13-019]] <<BR>> (M_{T2}, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T2SUS13019new.png|NLL]] ||exceeds official line ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/|ATLAS-CONF-2013-047]] <<BR>> (ATLAS hadronic TGQ, 8.0 TeV, 20.30/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2ATLAS_CONF_2013_047new.png|NLL]] ||not good <<BR>> -> official data is not good, so it's OK ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12005|SUS-12-005 SUS-11-024]] <<BR>> (None, 7.0 TeV, 4.70/fb) ||not available ||YES | NO ||not available ||not yet done <<BR>> -> no experimental result! <<BR>> -> check database entry! ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS11022|SUS-11-022]] <<BR>> (\alpha_{T}, 7.0 TeV, 4.98/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2SUS11022new.png|NLL]] ||<<BR>>  -> slha files with 7TeV not yet available ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12011|SUS-12-011]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||not available ||YES | NO ||not available ||not yet done <<BR>> -> no experimental result! <<BR>> -> check database entry! ||




----
/!\ '''End of edit conflict'''

----

----
/!\ '''Edit conflict - other version:'''

----
=== T2bb ===
([[SmsDictionary#T2bb|T2bb]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13018|SUS-13-018]] <<BR>> (SUS-13-018, 8.0 TeV, 19.40/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T2bbSUS13018new.png|NLL]] ||not so bad, what's with the spike for small M(mother), offshell regions? ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12028|SUS-12-028]] <<BR>> (\alpha_{T}, 8.0 TeV, 11.70/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2bbSUS12028new.png|NLL]] ||looks quite good <<BR>> (see also above) ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13019|SUS-13-019]] <<BR>> (M_{T2}, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T2bbSUS13019new.png|NLL]] ||seems to be quite OK ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-053/|ATLAS-CONF-2013-053]] <<BR>> (ATLAS 2 b + \slash{E}_{T}, 8.0 TeV, 20.10/fb)<<BR>> superseded by: [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-05/|SUSY-2013-05]] ||(None, None)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T2bbATLAS_CONF_2013_053new.png|NLL]] ||no official line available ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-05/|SUSY-2013-05]] <<BR>> (ATLAS 2b, 8.0 TeV, 20.10/fb)<<BR>> supersedes: [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-001/|ATLAS_CONF_2013_001]] ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2bbSUSY_2013_05new.png|NLL]] ||not so bad <<BR>> was there a smoothing of the official curve? <<BR>> what's with small M(mother) < 200GeV ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS11022|SUS-11-022]] <<BR>> (\alpha_{T}, 7.0 TeV, 4.98/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2bbSUS11022new.png|NLL]] ||not done yet <<BR>>  -> slha files with 7TeV not yet available ||




----
/!\ '''Edit conflict - your version:'''

----
=== T2bb ===
([[SmsDictionary#T2bb|T2bb]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13018|SUS-13-018]] <<BR>> (SUS-13-018, 8.0 TeV, 19.40/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T2bbSUS13018new.png|NLL]] ||not so bad, what's with the spike for small M(mother), offshell regions? ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12028|SUS-12-028]] <<BR>> (\alpha_{T}, 8.0 TeV, 11.70/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2bbSUS12028new.png|NLL]] ||looks quite good <<BR>> (see also above) ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13019|SUS-13-019]] <<BR>> (M_{T2}, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T2bbSUS13019new.png|NLL]] ||seems to be quite OK ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-053/|ATLAS-CONF-2013-053]] <<BR>> (ATLAS 2 b + \slash{E}_{T}, 8.0 TeV, 20.10/fb)<<BR>> superseded by: [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-05/|SUSY-2013-05]] ||(None, None)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T2bbATLAS_CONF_2013_053new.png|NLL]] ||no official line available ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-05/|SUSY-2013-05]] <<BR>> (ATLAS 2b, 8.0 TeV, 20.10/fb)<<BR>> supersedes: [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-001/|ATLAS_CONF_2013_001]] ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2bbSUSY_2013_05new.png|NLL]] ||not so bad <<BR>> was there a smoothing of the official curve? <<BR>> what's with small M(mother) < 200GeV ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS11022|SUS-11-022]] <<BR>> (\alpha_{T}, 7.0 TeV, 4.98/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2bbSUS11022new.png|NLL]] ||not done yet <<BR>>  -> slha files with 7TeV not yet available ||




----
/!\ '''End of edit conflict'''

----

----
/!\ '''Edit conflict - other version:'''

----
=== T2tt ===
([[SmsDictionary#T2tt|T2tt]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13011|SUS-13-011]] <<BR>> (leptonic stop, 8.0 TeV, 19.50/fb) ||None ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2ttSUS13011new.png|NLL]] ||looks quite good <<BR>> (see also above) ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13004|SUS-13-004]] <<BR>> (razor (R^{2} and M_{T}), 8.0 TeV, 19.30/fb) ||None ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2ttSUS13004new.png|NLL]] ||OK except for small M(mother) ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12028|SUS-12-028]] <<BR>> (\alpha_{T}, 8.0 TeV, 11.70/fb) ||None ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2ttSUS12028new.png|NLL]] ||check thresholds for this ||
||[[https://twiki.cern.ch/twiki/bin/viewauth/CMS/PhysicsResultsSUS14011|SUS-14-011]] <<BR>> (razor, 8.0 TeV, 19.70/fb) ||None ||YES | NO ||done with 10000 events <<BR>> [[attachment:T2ttSUS14011new.png|NLL]] ||not yet done ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13019|SUS-13-019]] <<BR>> (M_{T2}, 8.0 TeV, 19.50/fb) ||None ||YES | NO ||done with 10000 events <<BR>> [[attachment:T2ttSUS13019new.png|NLL]] ||OK except for small M(mother), offshell? ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13015|SUS-13-015]] <<BR>> (None, 8.0 TeV, 19.40/fb) ||None ||NO | NO ||done with 10000 events <<BR>> [[attachment:T2ttSUS13015new.png|NLL]] ||not yet done -> no constraints! ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2012-166/|ATLAS-CONF-2012-166]] <<BR>> (ATLAS leptonic stop, 8.0 TeV, 13.00 fb-1/fb) ||None ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2ttATLAS_CONF_2012_166new.png|NLL]] ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-024/|ATLAS-CONF-2013-024]] <<BR>> (ATLAS hadronic stop, 8.0 TeV, 21.00 fb-1/fb) ||None ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2ttATLAS_CONF_2013_024new.png|NLL]] ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-037/|ATLAS-CONF-2013-037]] <<BR>> (ATLAS leptonic stop, 8.0 TeV, 20.70 fb-1/fb) ||None ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2ttATLAS_CONF_2013_037new.png|NLL]] ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-065/|ATLAS-CONF-2013-065]] <<BR>> (ATLAS dileptonic stop, 8.0 TeV, 20.30/fb) ||None ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2ttATLAS_CONF_2013_065new.png|NLL]] ||no official line available ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/|ATLAS-SUSY-2013-15]] <<BR>> (ATLAS (aysmmetric) stop, 8.0 TeV, 20.30/fb) ||None ||YES | NO ||done with 10000 events <<BR>> [[attachment:T2ttSUSY_2013_15new.png|NLL]] ||not yet done-> no axes, no upper limits! ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-19/|ATLAS-SUSY-2013-19]] <<BR>> (ATLAS stop dilepton, 8.0 TeV, 20.30/fb) ||None ||YES | NO ||done with 10000 events <<BR>> [[attachment:T2ttSUSY_2013_19new.png|NLL]] ||no official line available ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS11030|SUS-11-030]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||None ||NO | NO ||done with 10000 events <<BR>> [[attachment:T2ttSUS11030new.png|NLL]] ||not yet done -> no constraints! ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS11022|SUS-11-022]] <<BR>> (\alpha_{T}, 7.0 TeV, 4.98/fb) ||None ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2ttSUS11022new.png|NLL]] ||not yet done ||




----
/!\ '''Edit conflict - your version:'''

----
=== T2tt ===
([[SmsDictionary#T2tt|T2tt]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13011|SUS-13-011]] <<BR>> (leptonic stop, 8.0 TeV, 19.50/fb) ||None ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2ttSUS13011new.png|NLL]] ||looks quite good <<BR>> (see also above) ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13004|SUS-13-004]] <<BR>> (razor (R^{2} and M_{T}), 8.0 TeV, 19.30/fb) ||None ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2ttSUS13004new.png|NLL]] ||OK except for small M(mother) ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12028|SUS-12-028]] <<BR>> (\alpha_{T}, 8.0 TeV, 11.70/fb) ||None ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2ttSUS12028new.png|NLL]] ||check thresholds for this ||
||[[https://twiki.cern.ch/twiki/bin/viewauth/CMS/PhysicsResultsSUS14011|SUS-14-011]] <<BR>> (razor, 8.0 TeV, 19.70/fb) ||None ||YES | NO ||done with 10000 events <<BR>> [[attachment:T2ttSUS14011new.png|NLL]] ||not yet done ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13019|SUS-13-019]] <<BR>> (M_{T2}, 8.0 TeV, 19.50/fb) ||None ||YES | NO ||done with 10000 events <<BR>> [[attachment:T2ttSUS13019new.png|NLL]] ||OK except for small M(mother), offshell? ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13015|SUS-13-015]] <<BR>> (None, 8.0 TeV, 19.40/fb) ||None ||NO | NO ||done with 10000 events <<BR>> [[attachment:T2ttSUS13015new.png|NLL]] ||not yet done -> no constraints! ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2012-166/|ATLAS-CONF-2012-166]] <<BR>> (ATLAS leptonic stop, 8.0 TeV, 13.00 fb-1/fb) ||None ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2ttATLAS_CONF_2012_166new.png|NLL]] ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-024/|ATLAS-CONF-2013-024]] <<BR>> (ATLAS hadronic stop, 8.0 TeV, 21.00 fb-1/fb) ||None ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2ttATLAS_CONF_2013_024new.png|NLL]] ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-037/|ATLAS-CONF-2013-037]] <<BR>> (ATLAS leptonic stop, 8.0 TeV, 20.70 fb-1/fb) ||None ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2ttATLAS_CONF_2013_037new.png|NLL]] ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-065/|ATLAS-CONF-2013-065]] <<BR>> (ATLAS dileptonic stop, 8.0 TeV, 20.30/fb) ||None ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2ttATLAS_CONF_2013_065new.png|NLL]] ||no official line available ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/|ATLAS-SUSY-2013-15]] <<BR>> (ATLAS (aysmmetric) stop, 8.0 TeV, 20.30/fb) ||None ||YES | NO ||done with 10000 events <<BR>> [[attachment:T2ttSUSY_2013_15new.png|NLL]] ||not yet done-> no axes, no upper limits! ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-19/|ATLAS-SUSY-2013-19]] <<BR>> (ATLAS stop dilepton, 8.0 TeV, 20.30/fb) ||None ||YES | NO ||done with 10000 events <<BR>> [[attachment:T2ttSUSY_2013_19new.png|NLL]] ||no official line available ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS11030|SUS-11-030]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||None ||NO | NO ||done with 10000 events <<BR>> [[attachment:T2ttSUS11030new.png|NLL]] ||not yet done -> no constraints! ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS11022|SUS-11-022]] <<BR>> (\alpha_{T}, 7.0 TeV, 4.98/fb) ||None ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2ttSUS11022new.png|NLL]] ||not yet done ||




----
/!\ '''End of edit conflict'''

----

----
/!\ '''Edit conflict - other version:'''

----
=== T5WW ===
([[SmsDictionary#T5WW|T5WW]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13013|SUS-13-013]] <<BR>> (None, 8.0 TeV, 19.50/fb) ||('massSplitting', 0.2)<<BR>>('massSplitting', 0.5)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T5WW020SUS13013new.png|NLL with massSplitting=0.2]] <<BR>> [[attachment:T5WW050SUS13013new.png|NLL with massSplitting=0.5]] <<BR>> ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/|ATLAS-CONF-2013-007]] <<BR>> (ATLAS SS+b, 8.0 TeV, 20.70 fb-1/fb) ||('M2/M0', 2.0)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T5WWx200ATLAS_CONF_2013_007new.png|NLL with M2/M0=2.0]] <<BR>> ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/|ATLAS-CONF-2013-047]] <<BR>> (ATLAS hadronic TGQ, 8.0 TeV, 20.30/fb) ||('fixedLSP', 6.00E+01 [GeV])<<BR>>('massSplitting', 0.5)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T5WWLSP060ATLAS_CONF_2013_047new.png|NLL with fixedLSP=6.00E+01 [GeV]]] <<BR>> [[attachment:T5WW050ATLAS_CONF_2013_047new.png|NLL with massSplitting=0.5]] <<BR>> ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/|ATLAS-CONF-2013-062]] <<BR>> (ATLAS soft leptons, 8.0 TeV, 20.00/fb) ||('fixedLSP', 6.00E+01 [GeV])<<BR>>('massSplitting', 0.5)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T5WWLSP060ATLAS_CONF_2013_062new.png|NLL with fixedLSP=6.00E+01 [GeV]]] <<BR>> [[attachment:T5WW050ATLAS_CONF_2013_062new.png|NLL with massSplitting=0.5]] <<BR>> ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-089/|ATLAS-CONF-2013-089]] <<BR>> (ATLAS Razor, 8.0 TeV, 20.30/fb) ||('fixedLSP', 6.00E+01 [GeV])<<BR>>('massSplitting', 0.5)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T5WWLSP060ATLAS_CONF_2013_089new.png|NLL with fixedLSP=6.00E+01 [GeV]]] <<BR>> [[attachment:T5WW050ATLAS_CONF_2013_089new.png|NLL with massSplitting=0.5]] <<BR>> ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-04/|SUSY-2013-04]] <<BR>> (ATLAS \ge 7 jets, 8.0 TeV, 20.30/fb) ||('massSplitting', 0.5)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:T5WW050SUSY_2013_04new.png|NLL with massSplitting=0.5]] <<BR>> ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/|SUSY-2013-09]] <<BR>> (ATLAS SS+b, 8.0 TeV, 20.30 fb-1/fb)<<BR>> supersedes: [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/|ATLAS-CONF-2013-007]] ||('M2/M0', 2.0)<<BR>>(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T5WWx200SUSY_2013_09new.png|NLL with M2/M0=2.0]] <<BR>> [[attachment:T5WWSUSY_2013_09new.png|NLL]] <<BR>> ||not yet done ||




----
/!\ '''Edit conflict - your version:'''

----
=== T5WW ===
([[SmsDictionary#T5WW|T5WW]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13013|SUS-13-013]] <<BR>> (None, 8.0 TeV, 19.50/fb) ||('massSplitting', 0.2)<<BR>>('massSplitting', 0.5)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T5WW020SUS13013new.png|NLL with massSplitting=0.2]] <<BR>> [[attachment:T5WW050SUS13013new.png|NLL with massSplitting=0.5]] <<BR>> ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/|ATLAS-CONF-2013-007]] <<BR>> (ATLAS SS+b, 8.0 TeV, 20.70 fb-1/fb) ||('M2/M0', 2.0)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T5WWx200ATLAS_CONF_2013_007new.png|NLL with M2/M0=2.0]] <<BR>> ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/|ATLAS-CONF-2013-047]] <<BR>> (ATLAS hadronic TGQ, 8.0 TeV, 20.30/fb) ||('fixedLSP', 6.00E+01 [GeV])<<BR>>('massSplitting', 0.5)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T5WWLSP060ATLAS_CONF_2013_047new.png|NLL with fixedLSP=6.00E+01 [GeV]]] <<BR>> [[attachment:T5WW050ATLAS_CONF_2013_047new.png|NLL with massSplitting=0.5]] <<BR>> ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/|ATLAS-CONF-2013-062]] <<BR>> (ATLAS soft leptons, 8.0 TeV, 20.00/fb) ||('fixedLSP', 6.00E+01 [GeV])<<BR>>('massSplitting', 0.5)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T5WWLSP060ATLAS_CONF_2013_062new.png|NLL with fixedLSP=6.00E+01 [GeV]]] <<BR>> [[attachment:T5WW050ATLAS_CONF_2013_062new.png|NLL with massSplitting=0.5]] <<BR>> ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-089/|ATLAS-CONF-2013-089]] <<BR>> (ATLAS Razor, 8.0 TeV, 20.30/fb) ||('fixedLSP', 6.00E+01 [GeV])<<BR>>('massSplitting', 0.5)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T5WWLSP060ATLAS_CONF_2013_089new.png|NLL with fixedLSP=6.00E+01 [GeV]]] <<BR>> [[attachment:T5WW050ATLAS_CONF_2013_089new.png|NLL with massSplitting=0.5]] <<BR>> ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-04/|SUSY-2013-04]] <<BR>> (ATLAS \ge 7 jets, 8.0 TeV, 20.30/fb) ||('massSplitting', 0.5)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:T5WW050SUSY_2013_04new.png|NLL with massSplitting=0.5]] <<BR>> ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/|SUSY-2013-09]] <<BR>> (ATLAS SS+b, 8.0 TeV, 20.30 fb-1/fb)<<BR>> supersedes: [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/|ATLAS-CONF-2013-007]] ||('M2/M0', 2.0)<<BR>>(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T5WWx200SUSY_2013_09new.png|NLL with M2/M0=2.0]] <<BR>> [[attachment:T5WWSUSY_2013_09new.png|NLL]] <<BR>> ||not yet done ||




----
/!\ '''End of edit conflict'''

----

----
/!\ '''Edit conflict - other version:'''

----
=== T6bbWW ===
([[SmsDictionary#T6bbWW|T6bbWW]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13011|SUS-13-011]] <<BR>> (leptonic stop, 8.0 TeV, 19.50/fb) ||('massSplitting', 0.75)<<BR>>('massSplitting', 0.25)<<BR>>('massSplitting', 0.5)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T6bbWW075SUS13011new.png|NLL with massSplitting=0.75]] <<BR>> [[attachment:T6bbWW025SUS13011new.png|NLL with massSplitting=0.25]] <<BR>> [[attachment:T6bbWW050SUS13011new.png|NLL with massSplitting=0.5]] <<BR>> ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-19/|ATLAS-SUSY-2013-19]] <<BR>> (ATLAS stop dilepton, 8.0 TeV, 20.30/fb) ||('M2/M0', 2.0)<<BR>>('fixedLSP', 1.00E+00 [GeV])<<BR>>('fixedM1', 3.00E+02 [GeV])<<BR>>('fixedM2', 1.06E+02 [GeV])<<BR>>('M2-M1', 1.00E+01 [GeV])<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T6bbWWx200SUSY_2013_19new.png|NLL with M2/M0=2.0]] <<BR>> [[attachment:T6bbWWLSP001SUSY_2013_19new.png|NLL with fixedLSP=1.00E+00 [GeV]]] <<BR>> [[attachment:T6bbWWM1300SUSY_2013_19new.png|NLL with fixedM1=3.00E+02 [GeV]]] <<BR>> [[attachment:T6bbWWC106SUSY_2013_19new.png|NLL with fixedM2=1.06E+02 [GeV]]] <<BR>> [[attachment:T6bbWWD010SUSY_2013_19new.png|NLL with M2-M1=1.00E+01 [GeV]]] <<BR>> ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2012-166/|ATLAS-CONF-2012-166]] <<BR>> (ATLAS leptonic stop, 8.0 TeV, 13.00 fb-1/fb)<<BR>> superseded by: [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-037/|ATLAS_CONF_2013_037]] ||('M2/M0', 2.0)<<BR>>('fixedM2', 1.50E+02 [GeV])<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T6bbWWx200ATLAS_CONF_2012_166new.png|NLL with M2/M0=2.0]] <<BR>> [[attachment:T6bbWWC150ATLAS_CONF_2012_166new.png|NLL with fixedM2=1.50E+02 [GeV]]] <<BR>> ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-048/|ATLAS-CONF-2013-048]] <<BR>> (ATLAS dileptonic stop, 8.0 TeV, 20.30/fb) ||('M2/M0', 2.0)<<BR>>('fixedLSP', 1.00E+00 [GeV])<<BR>>('fixedM1', 3.00E+02 [GeV])<<BR>>('M2-M1', 1.00E+01 [GeV])<<BR>>('fixedM2', 1.50E+02 [GeV])<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T6bbWWx200ATLAS_CONF_2013_048new.png|NLL with M2/M0=2.0]] <<BR>> [[attachment:T6bbWWLSP001ATLAS_CONF_2013_048new.png|NLL with fixedLSP=1.00E+00 [GeV]]] <<BR>> [[attachment:T6bbWWM1300ATLAS_CONF_2013_048new.png|NLL with fixedM1=3.00E+02 [GeV]]] <<BR>> [[attachment:T6bbWWD010ATLAS_CONF_2013_048new.png|NLL with M2-M1=1.00E+01 [GeV]]] <<BR>> [[attachment:T6bbWWC150ATLAS_CONF_2013_048new.png|NLL with fixedM2=1.50E+02 [GeV]]] <<BR>> ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-037/|ATLAS-CONF-2013-037]] <<BR>> (ATLAS leptonic stop, 8.0 TeV, 20.70 fb-1/fb)<<BR>> supersedes: [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2012-166/|ATLAS_CONF_2012_166]] ||('M2/M0', 2.0)<<BR>>('fixedM2', 1.50E+02 [GeV])<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T6bbWWx200ATLAS_CONF_2013_037new.png|NLL with M2/M0=2.0]] <<BR>> [[attachment:T6bbWWC150ATLAS_CONF_2013_037new.png|NLL with fixedM2=1.50E+02 [GeV]]] <<BR>> ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/|ATLAS-SUSY-2013-15]] <<BR>> (ATLAS (aysmmetric) stop, 8.0 TeV, 20.30/fb) ||not available ||NO | NO ||not available ||not yet done <<BR>> -> no experimental result! <<BR>> -> check database entry! ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-065/|ATLAS-CONF-2013-065]] <<BR>> (ATLAS dileptonic stop, 8.0 TeV, 20.30/fb) ||('fixedM1', 3.00E+02 [GeV])<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T6bbWWM1300ATLAS_CONF_2013_065new.png|NLL with fixedM1=3.00E+02 [GeV]]] <<BR>> ||not yet done ||




----
/!\ '''Edit conflict - your version:'''

----
=== T6bbWW ===
([[SmsDictionary#T6bbWW|T6bbWW]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13011|SUS-13-011]] <<BR>> (leptonic stop, 8.0 TeV, 19.50/fb) ||('massSplitting', 0.75)<<BR>>('massSplitting', 0.25)<<BR>>('massSplitting', 0.5)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T6bbWW075SUS13011new.png|NLL with massSplitting=0.75]] <<BR>> [[attachment:T6bbWW025SUS13011new.png|NLL with massSplitting=0.25]] <<BR>> [[attachment:T6bbWW050SUS13011new.png|NLL with massSplitting=0.5]] <<BR>> ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-19/|ATLAS-SUSY-2013-19]] <<BR>> (ATLAS stop dilepton, 8.0 TeV, 20.30/fb) ||('M2/M0', 2.0)<<BR>>('fixedLSP', 1.00E+00 [GeV])<<BR>>('fixedM1', 3.00E+02 [GeV])<<BR>>('fixedM2', 1.06E+02 [GeV])<<BR>>('M2-M1', 1.00E+01 [GeV])<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T6bbWWx200SUSY_2013_19new.png|NLL with M2/M0=2.0]] <<BR>> [[attachment:T6bbWWLSP001SUSY_2013_19new.png|NLL with fixedLSP=1.00E+00 [GeV]]] <<BR>> [[attachment:T6bbWWM1300SUSY_2013_19new.png|NLL with fixedM1=3.00E+02 [GeV]]] <<BR>> [[attachment:T6bbWWC106SUSY_2013_19new.png|NLL with fixedM2=1.06E+02 [GeV]]] <<BR>> [[attachment:T6bbWWD010SUSY_2013_19new.png|NLL with M2-M1=1.00E+01 [GeV]]] <<BR>> ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2012-166/|ATLAS-CONF-2012-166]] <<BR>> (ATLAS leptonic stop, 8.0 TeV, 13.00 fb-1/fb)<<BR>> superseded by: [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-037/|ATLAS_CONF_2013_037]] ||('M2/M0', 2.0)<<BR>>('fixedM2', 1.50E+02 [GeV])<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T6bbWWx200ATLAS_CONF_2012_166new.png|NLL with M2/M0=2.0]] <<BR>> [[attachment:T6bbWWC150ATLAS_CONF_2012_166new.png|NLL with fixedM2=1.50E+02 [GeV]]] <<BR>> ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-048/|ATLAS-CONF-2013-048]] <<BR>> (ATLAS dileptonic stop, 8.0 TeV, 20.30/fb) ||('M2/M0', 2.0)<<BR>>('fixedLSP', 1.00E+00 [GeV])<<BR>>('fixedM1', 3.00E+02 [GeV])<<BR>>('M2-M1', 1.00E+01 [GeV])<<BR>>('fixedM2', 1.50E+02 [GeV])<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T6bbWWx200ATLAS_CONF_2013_048new.png|NLL with M2/M0=2.0]] <<BR>> [[attachment:T6bbWWLSP001ATLAS_CONF_2013_048new.png|NLL with fixedLSP=1.00E+00 [GeV]]] <<BR>> [[attachment:T6bbWWM1300ATLAS_CONF_2013_048new.png|NLL with fixedM1=3.00E+02 [GeV]]] <<BR>> [[attachment:T6bbWWD010ATLAS_CONF_2013_048new.png|NLL with M2-M1=1.00E+01 [GeV]]] <<BR>> [[attachment:T6bbWWC150ATLAS_CONF_2013_048new.png|NLL with fixedM2=1.50E+02 [GeV]]] <<BR>> ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-037/|ATLAS-CONF-2013-037]] <<BR>> (ATLAS leptonic stop, 8.0 TeV, 20.70 fb-1/fb)<<BR>> supersedes: [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2012-166/|ATLAS_CONF_2012_166]] ||('M2/M0', 2.0)<<BR>>('fixedM2', 1.50E+02 [GeV])<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T6bbWWx200ATLAS_CONF_2013_037new.png|NLL with M2/M0=2.0]] <<BR>> [[attachment:T6bbWWC150ATLAS_CONF_2013_037new.png|NLL with fixedM2=1.50E+02 [GeV]]] <<BR>> ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/|ATLAS-SUSY-2013-15]] <<BR>> (ATLAS (aysmmetric) stop, 8.0 TeV, 20.30/fb) ||not available ||NO | NO ||not available ||not yet done <<BR>> -> no experimental result! <<BR>> -> check database entry! ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-065/|ATLAS-CONF-2013-065]] <<BR>> (ATLAS dileptonic stop, 8.0 TeV, 20.30/fb) ||('fixedM1', 3.00E+02 [GeV])<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T6bbWWM1300ATLAS_CONF_2013_065new.png|NLL with fixedM1=3.00E+02 [GeV]]] <<BR>> ||not yet done ||




----
/!\ '''End of edit conflict'''

----

----
/!\ '''Edit conflict - other version:'''

----
=== T6ttWW ===
=== TChiChipmSlepL ===
=== TChiChipmSlepStau ===
=== TChiWZ ===
([[SmsDictionary#TChiWZ|TChiWZ]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12022|SUS-12-022]] <<BR>> (weakinos, 8.0 TeV, 9.20/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:TChiWZSUS12022new.png|LO * 1.2]] ||not so bad,but a single allowed point in the excluded region ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-11/|SUSY-2013-11]] <<BR>> (ATLAS dilepton, 8.0 TeV, 20.30/fb) ||(None, None)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:TChiWZSUSY_2013_11new.png|LO * 1.2]] ||not yet done ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsEXO11045SUS11013,|SUS-11-013]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||not available ||NO | NO ||not available ||not yet done <<BR>> -> no experimental result! <<BR>> -> check database entry! ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12006|SUS-12-006]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||not available ||NO | NO ||not available ||not yet done <<BR>> -> no experimental result! <<BR>> -> check database entry! ||
||[[None|SUS-12-006]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||not available ||NO | NO ||not available ||not yet done <<BR>> -> no experimental result! <<BR>> -> check database entry! ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12006|SUS-12-006]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||not available ||NO | NO ||done with 10000 events <<BR>> [[attachment:TChiWZSUS12006COMBnew.png|LO * 1.2]] ||not yet done -> no constraints! ||




----
/!\ '''Edit conflict - your version:'''

----
=== T6ttWW ===
=== TChiChipmSlepL ===
=== TChiChipmSlepStau ===
=== TChiWZ ===
([[SmsDictionary#TChiWZ|TChiWZ]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12022|SUS-12-022]] <<BR>> (weakinos, 8.0 TeV, 9.20/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:TChiWZSUS12022new.png|LO * 1.2]] ||not so bad,but a single allowed point in the excluded region ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-11/|SUSY-2013-11]] <<BR>> (ATLAS dilepton, 8.0 TeV, 20.30/fb) ||(None, None)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:TChiWZSUSY_2013_11new.png|LO * 1.2]] ||not yet done ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsEXO11045SUS11013,|SUS-11-013]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||not available ||NO | NO ||not available ||not yet done <<BR>> -> no experimental result! <<BR>> -> check database entry! ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12006|SUS-12-006]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||not available ||NO | NO ||not available ||not yet done <<BR>> -> no experimental result! <<BR>> -> check database entry! ||
||[[None|SUS-12-006]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||not available ||NO | NO ||not available ||not yet done <<BR>> -> no experimental result! <<BR>> -> check database entry! ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12006|SUS-12-006]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||not available ||NO | NO ||done with 10000 events <<BR>> [[attachment:TChiWZSUS12006COMBnew.png|LO * 1.2]] ||not yet done -> no constraints! ||




----
/!\ '''End of edit conflict'''

----
([[SmsDictionary#TChiWZon|TChiWZon]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13006|SUS-13-006]] <<BR>> (weakinos, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:TChiWZonSUS13006new.png|LO * 1.2]] ||looks quite good <<BR>> (see also above) ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-035/|ATLAS-CONF-2013-035]] <<BR>> (ATLAS trilepton weakinos, 8.0 TeV, 20.70 fb-1/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:TChiWZonATLAS_CONF_2013_035new.png|LO * 1.2]] ||looks good <<BR>> (see above) <<BR>> -> check what's wrong with the official line ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-12/|SUSY-2013-12]] <<BR>> (ATLAS trilepton inc Wh decay, 8.0 TeV, 20.30/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:TChiWZonSUSY_2013_12new.png|LO * 1.2]] ||SUSY-2013-12 is not finally implemented in the database <<BR>> -> exclusionline will be available <<BR>> -> check what's wrong with the title ||




([[SmsDictionary#TChiWZoff|TChiWZoff]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13006|SUS-13-006]] <<BR>> (weakinos, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:TChiWZoffSUS13006new.png|LO * 1.2]] ||looks quite good <<BR>> (see also above) ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-035/|ATLAS-CONF-2013-035]] <<BR>> (ATLAS trilepton weakinos, 8.0 TeV, 20.70 fb-1/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:TChiWZoffATLAS_CONF_2013_035new.png|LO * 1.2]] ||looks good <<BR>> (see above) <<BR>> -> check what's wrong with the official line ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-12/|SUSY-2013-12]] <<BR>> (ATLAS trilepton inc Wh decay, 8.0 TeV, 20.30/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:TChiWZoffSUSY_2013_12new.png|LO * 1.2]] ||SUSY-2013-12 is not finally implemented in the database <<BR>> -> exclusionline will be available <<BR>> -> check what's wrong with the title ||




----
/!\ '''Edit conflict - other version:'''

----
([[SmsDictionary#TChiWZon|TChiWZon]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13006|SUS-13-006]] <<BR>> (weakinos, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:TChiWZonSUS13006new.png|LO * 1.2]] ||looks quite good <<BR>> (see also above) ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-035/|ATLAS-CONF-2013-035]] <<BR>> (ATLAS trilepton weakinos, 8.0 TeV, 20.70 fb-1/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:TChiWZonATLAS_CONF_2013_035new.png|LO * 1.2]] ||looks good <<BR>> (see above) <<BR>> -> check what's wrong with the official line ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-12/|SUSY-2013-12]] <<BR>> (ATLAS trilepton inc Wh decay, 8.0 TeV, 20.30/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:TChiWZonSUSY_2013_12new.png|LO * 1.2]] ||SUSY-2013-12 is not finally implemented in the database <<BR>> -> exclusionline will be available <<BR>> -> check what's wrong with the title ||




([[SmsDictionary#TChiWZoff|TChiWZoff]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13006|SUS-13-006]] <<BR>> (weakinos, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:TChiWZoffSUS13006new.png|LO * 1.2]] ||looks quite good <<BR>> (see also above) ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-035/|ATLAS-CONF-2013-035]] <<BR>> (ATLAS trilepton weakinos, 8.0 TeV, 20.70 fb-1/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:TChiWZoffATLAS_CONF_2013_035new.png|LO * 1.2]] ||looks good <<BR>> (see above) <<BR>> -> check what's wrong with the official line ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-12/|SUSY-2013-12]] <<BR>> (ATLAS trilepton inc Wh decay, 8.0 TeV, 20.30/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:TChiWZoffSUSY_2013_12new.png|LO * 1.2]] ||SUSY-2013-12 is not finally implemented in the database <<BR>> -> exclusionline will be available <<BR>> -> check what's wrong with the title ||




----
/!\ '''Edit conflict - your version:'''

----

----
/!\ '''End of edit conflict'''

----
=== TSlepSlep ===
([[SmsDictionary#TSlepSlep|TSlepSlep]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12022|SUS-12-022]] <<BR>> (weakinos, 8.0 TeV, 9.20/fb) ||None ||YES | YES ||done with 10000 events <<BR>> [[attachment:TSlepSlepSUS12022new.png|LO * 1.2]] ||not good, exceeds offficial line ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13006|SUS-13-006]] <<BR>> (weakinos, 8.0 TeV, 19.50/fb) ||None ||YES | NO ||done with 10000 events <<BR>> [[attachment:TSlepSlepSUS13006new.png|LO * 1.2]] ||not good, exceeds offficial line ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-049/|ATLAS-CONF-2013-049]] <<BR>> (ATLAS OS e/\mu, 8.0 TeV, 20.30/fb) ||None ||YES | YES ||done with 10000 events <<BR>> [[attachment:TSlepSlepATLAS_CONF_2013_049new.png|LO * 1.2]] ||looks quite good <<BR>> (see also above) ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-11/|SUSY-2013-11]] <<BR>> (ATLAS dilepton, 8.0 TeV, 20.30/fb) ||None ||YES | NO ||done with 10000 events <<BR>> [[attachment:TSlepSlepSUSY_2013_11new.png|LO * 1.2]] ||no official exclusion line available ||


