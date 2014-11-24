#acl +DeveloperGroup:read,write,revert -All:write,read Default
<<LockedPage()>>

== New Validation Tests using SmodelS 1.0 ==
== current status: ==
||topology ||available results <<BR>> in database ||plots <<BR>> produced ||very <<BR>> well ||quite <<BR>> good ||check <<BR>>  excluded <<BR>> region ||database <<BR>> problems ||no excl. <<BR>> line ||has to be split to <<BR>> on/off-shell ||unknown <<BR>> errors ||
||T1 ||7 ||5 ||2 ||3 || ||2 || || || ||
||T1tttt ||21 ||18 ||13 ||5 || ||3 || || || ||
||T1ttttoff ||8 ||7 ||4 || ||3 ||1 || || || ||
||T1bbbb ||9 ||9 ||6 ||2 ||1 || || || || ||
||T2 ||7 ||5 ||2 ||1 ||2 ||2 || || || ||
||T2bb ||6 ||4 ||1 ||3 ||1 || ||1 || || ||
||T2tt ||14 ||6 ||2 || || ||3 ||3 ||1 ||1 ||
||T5WW ||11 ||11 ||1 || || || ||5 ||3 ||2 ||
||T6bbWW ||19 ||18 ||2 ||6 ||2 ||1 ||4 ||4 || ||
||T6ttWW ||11 ||11 ||2 ||2 || ||2 || ||5 || ||
||TChiChipmSlepL ||11 ||11 ||4 || || ||3 ||2 || || ||
||TChiChipmStauL ||2 ||2 || || || || ||2 || || ||
||TChiWZ ||6 ||1 || ||1 || ||5 || || || ||
||TChiWZon ||3 ||3 ||2 || || || ||1 || || ||
||TChiWZoff ||3 ||3 || ||2 || || ||1 || || ||
||TSlepSlep ||4 ||4 ||2 ||2 || || || || || ||
||'''total''' ||'''142<<BR>>''' ||'''116<<BR>>''' ||'''44<<BR>>''' ||'''25<<BR>>''' ||'''9<<BR>>''' ||'''20<<BR>>''' ||'''19<<BR>>''' ||'''10<<BR>>''' ||'''13<<BR>>''' ||


=== topologies still needed to be validated ===
these are all topologies in the database, which have not been validated so far. Do we need all of them?

T2bbWWoff (would be nice to have)'''<<BR>>'''

T6ZZtt (same as T6ttZZ, I would suggest T6ZZtt, so ordering in the name as in sequence of vertices''') '''T6ttZZ (call T6ZZtt? => found it in SUSY_2013_08 and CONF_2013_05 both have ~t2 -> Z~t1, so I renamed it)'''<<BR>>'''''' '''

TChiChiSlepSlep (very particular scenario: higgsino neutralino2,3, light slepR, low priority)'''<<BR>>'''

TStauStau (limits too weak, no exclusion) '''<<BR>>'''

TChiWW (priority)'''<<BR>>'''

T5tttt (priority, but only one analysis has more than one plane)'''<<BR>>'''

TChiWH (ok, priority)'''<<BR>>'''

TChiChipmSlepStau (we would want validation plots, you have already produced the cross sections for this, just BR need to be changed?) '''<<BR>>'''

T2bbWW (low priority?)'''<<BR>>'''

T1tbtb (this is gluino decaing to chargino, which is mass degenerate with neutralino, chargino decay invisible, it would be nice to have the validation plot, this would test the mass compression) '''<<BR>>'''

T6bbWWoff (priority) '''<<BR>>'''

T6HHtt (same topology as T6ttHH, in SUS13021 and SUS13024 it's ~t2->H~t1, so I renamed it to T6HHtt) '''<<BR>>'''

''' '''''' '''

T4tbWoff (this is also for degenerate chargino/neutralino, can we treat this as T1tbtb? Im not sure I understand which result this is...)'''<<BR>>'''

TGQ (didnt you alread do this when reproducing the old validation plots?) '''<<BR>>'''

=== Low priority ===
T3lh (only 7 TeV results, again, remove h from name?)'''<<BR>>'''

TChiZZ (only 7 TeV results)'''<<BR>>'''

T5gg (only 7TeV results? gravitino LSP)'''<<BR>>'''

T3tauh (only 7 TeV results, maybe call it T3tau -- h is for higgs?)'''<<BR>>'''

TChipChimStauSnu (only one plane in all results)'''<<BR>>'''

T5WH (result only in one plane, not useful)'''<<BR>>'''

T5ZZInc (only 7 TeV, one plane)'''<<BR>>'''

T2FVttcc (smodels doesn't know particle 'c') (change to T2cc? we dont care about the initial stop and FV?)'''<<BR>>'''

T5tbtbWoff (only one result, one plane)'''<<BR>>'''

T2cc (smodels doesn't know particle 'c') '''<<BR>>'''

T6bbZZ  (only one plane)'''<<BR>>'''

TChipChimSlepSnu (only one plane in all results)'''<<BR>>'''

T2llnunubb (is this a real topology? there is no pas, I would assume its a fake topology from Doris or me, can we delet the RazorMono directory?)'''<<BR>>'''

T2bW (this should be T6bbWW, but only 7 TeV result)'''<<BR>>'''

TChiChipmStauStau (only one plane in all results) '''<<BR>>'''

T5tctc (smodels doesn't know particle 'c')  '''<<BR>>'''

T5ZZ (only 7 TeV, one plane)'''<<BR>>'''

T3tbbbWoff (only one plane)'''<<BR>>'''

T2ttComb (this is mixture of T2tt and T6bbWW? no validation for now?!)

===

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
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12026|SUS-12-026]] <<BR>> (multileptons, 8.0 TeV, 9.20/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS12026new.png|NLL]] ||NEW, Removed additional points from exclusionLine <<BR>> to many points with high gluino mass excluded ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13012|SUS-13-012]] <<BR>> (RA2, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13012new.png|NLL]] ||NEW, split into on/off-region <<BR>> constraint for T1ttttoff=? ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12024|SUS-12-024]] <<BR>> (\slash{E}_{T}+b, 8.0 TeV, 19.40/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS12024new.png|NLL]] ||NEW, split into onoff-region <<BR>> constraint for T1ttttoff=? ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13004|SUS-13-004]] <<BR>> (razor (R^{2} and M_{T}), 8.0 TeV, 19.30/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13004new.png|NLL]] ||NEW, split into on/off-region <<BR>> constraint for T1ttttoff=? ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12029|SUS-12-017]] <<BR>> (None, 8.0 TeV, 10.50/fb) ||(None, None)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:T1ttttSUS12017new.png|NLL]] ||there is something strange with this analysis, has to be checked ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12028|SUS-12-028]] <<BR>> (\alpha_{T}, 8.0 TeV, 11.70/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS12028new.png|NLL]] ||looks quite good <<BR>> (see also above) ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13007|SUS-13-007]] <<BR>> (e/\mu DP, 8.0 TeV, 19.30/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13007new.png|NLL]] ||NEW, split into on/off-region <<BR>> constraint for T1ttttoff=? ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13002|SUS-13-002]] <<BR>> (multilepton, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13002new.png|NLL]] ||NEW, Removed additional points from exclusionLine ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13008|SUS-13-008]] <<BR>> (None, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13008new.png|NLL]] ||NEW, Removed additional points von exclusionLine ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13013|SUS-13-013]] <<BR>> (None, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13013new.png|NLL]] ||NEW, split into on/off-region <<BR>> constraint for T1ttttoff=? ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13016|SUS-13-016]] <<BR>> (OS + b, 8.0 TeV, 19.70/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13016new.png|NLL]] ||NEW, split into on/off-region <<BR>> constraint for T1ttttoff=?, <<BR>> to low ||
||[[https://twiki.cern.ch/twiki/bin/viewauth/CMS/PhysicsResultsSUS14011|SUS-14-011]] <<BR>> (razor, 8.0 TeV, 19.70/fb) ||(None, None)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:T1ttttSUS14011new.png|NLL]] ||NEW, Anlysis completly new included in database ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13019|SUS-13-019]] <<BR>> (M_{T2}, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T1ttttSUS13019new.png|NLL]] ||NEW, split into on/off-region <<BR>> constraint for T1ttttoff=? ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2012-105/|ATLAS-CONF-2012-105]] <<BR>> (ATLAS SS, 8.0 TeV, 5.80/fb) ||(None, None)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T1ttttATLAS_CONF_2012_105new.png|NLL]] ||really good ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/|ATLAS-CONF-2013-007]] <<BR>> (ATLAS SS+b, 8.0 TeV, 20.70 fb-1/fb) ||(None, None)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T1ttttATLAS_CONF_2013_007new.png|NLL]] ||nice ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-061/|ATLAS-CONF-2013-061]] <<BR>> (ATLAS \geq 3 b, 8.0 TeV, 20.10 fb-1/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttATLAS_CONF_2013_061new.png|NLL]] ||NEW, no official exclusion line available <<BR>> digitized exclusion line by hand ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-04/|SUSY-2013-04]] <<BR>> (ATLAS \ge 7 jets, 8.0 TeV, 20.30/fb) ||(None, None)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUSY_2013_04new.png|NLL]] ||no official limits, sms.py digitized by hand <<BR>> -> mass region much smaller than what they used to derive the exclusion line ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/|SUSY-2013-09]] <<BR>> (ATLAS SS+b, 8.0 TeV, 20.30/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T1ttttSUSY_2013_09new.png|NLL]] ||Anlysis completly new included in database <<BR>> has to be checked <<BR>> digitized exclusion lines by hand, <<BR>> still not working :( I will overwork it ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsEXO11045SUS11013,|SUS-11-013]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||not available ||NO | NO ||not available ||no Axes, no constraint... <<BR>> convert.py does not work --> I do not know what to do ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12002|SUS-12-002]] <<BR>> (M_{T2}b, 7.0 TeV, 4.73/fb) ||(None, None)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:T1ttttSUS12002bnew.png|NLL]] <<BR>> ||NEW, exclusion line has to be cut ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS11022|SUS-11-022]] <<BR>> (\alpha_{T}, 7.0 TeV, 4.98/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttSUS11022new.png|NLL]] ||NEW, exclusion line has to be cut ||




=== T1ttttoff ===
([[SmsDictionary#T1ttttoff|T1ttttoff]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13012|SUS-13-012]] <<BR>> (RA2, 8.0 TeV, 19.5/fb) ||(None, None)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:T1ttttoffSUS13012new.png|NLL]] <<BR>> ||without comment ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12024|SUS-12-024]] <<BR>> (\slash{E}_{T}+b, 8.0 TeV, 19.4/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1ttttoffSUS12024new.png|NLL]] <<BR>> ||without comment ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13004|SUS-13-004]] <<BR>> (razor (R^{2} and M_{T}), 8.0 TeV, 19.3/fb)<<BR>> superseded by: [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS14011|SUS14011]] ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T1ttttoffSUS13004new.png|NLL]] <<BR>> ||without comment ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13007|SUS-13-007]] <<BR>> (e/\mu DP, 8.0 TeV, 19.3/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T1ttttoffSUS13007new.png|NLL]] <<BR>> ||without comment ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13013|SUS-13-013]] <<BR>> (None, 8.0 TeV, 19.5/fb) ||(None, None)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:T1ttttoffSUS13013new.png|NLL]] <<BR>> ||not yet done ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13016|SUS-13-016]] <<BR>> (OS + b, 8.0 TeV, 19.7/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T1ttttoffSUS13016new.png|NLL]] <<BR>> ||without comment ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS14011|SUS-14-011]] <<BR>> (razor, 8.0 TeV, 19.3/fb) ||(None, None)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:T1ttttoffSUS14011new.png|NLL]] <<BR>> ||without comment ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13019|SUS-13-019]] <<BR>> (M_{T2}, 8.0 TeV, 19.5/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T1ttttoffSUS13019new.png|NLL]] <<BR>> ||without comment ||




=== T1bbbb ===
([[SmsDictionary#T1bbbb|T1bbbb]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12024|SUS-12-024]] <<BR>> (\slash{E}_{T}+b, 8.0 TeV, 19.40/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1bbbbSUS12024new.png|NLL]] <<BR>> ||to many points with high gluino mass excluded ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13004|SUS-13-004]] <<BR>> (razor (R^{2} and M_{T}), 8.0 TeV, 19.30/fb)<<BR>> superseded by: [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS14011|SUS14011]] ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1bbbbSUS13004new.png|NLL]] <<BR>> ||good ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12028|SUS-12-028]] <<BR>> (\alpha_{T}, 8.0 TeV, 11.70/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1bbbbSUS12028new.png|NLL]] <<BR>> ||good ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS14011|SUS-14-011]] <<BR>> (razor, 8.0 TeV, 19.30 fb-1/fb) ||(None, None)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:T1bbbbSUS14011new.png|NLL]] <<BR>> ||good ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13019|SUS-13-019]] <<BR>> (M_{T2}, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T1bbbbSUS13019new.png|NLL]] <<BR>> ||good ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-061/|ATLAS-CONF-2013-061]] <<BR>> (ATLAS \geq 3 b, 8.0 TeV, 20.10 fb-1/fb)<<BR>> superseded by: [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-05/|SUSY-2013-05]] ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1bbbbATLAS_CONF_2013_061new.png|NLL]] <<BR>> ||good ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12002|SUS-12-002]] <<BR>> (M_{T2}b, 7.0 TeV, 4.73 fb-1/fb) ||(None, None)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:T1bbbbSUS12002bnew.png|NLL]] <<BR>> ||exclusion line has to be cut ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS11022|SUS-11-022]] <<BR>> (\alpha_{T}, 7.0 TeV, 4.98/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T1bbbbSUS11022new.png|NLL]] <<BR>> ||good ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12011|SUS-12-011]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T1bbbbSUS12011new.png|NLL]] <<BR>> ||not so good, please check ||




=== T2 ===
([[SmsDictionary#T2|T2]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13012|SUS-13-012]] <<BR>> (RA2, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T2SUS13012new.png|NLL]] ||OK <<BR>> (see above) ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12028|SUS-12-028]] <<BR>> (\alpha_{T}, 8.0 TeV, 11.70/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2SUS12028new.png|NLL]] ||OK ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13019|SUS-13-019]] <<BR>> (M_{T2}, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T2SUS13019new.png|NLL]] ||exceeds official line ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/|ATLAS-CONF-2013-047]] <<BR>> (ATLAS hadronic TGQ, 8.0 TeV, 20.30/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2ATLAS_CONF_2013_047new.png|NLL]] ||not good <<BR>> -> official data is not good, so it's OK ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12005|SUS-12-005 SUS-11-024]] <<BR>> (None, 7.0 TeV, 4.70/fb) ||not available ||YES | NO ||not available ||not yet done <<BR>> -> no experimental result! <<BR>> -> check database entry! ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS11022|SUS-11-022]] <<BR>> (\alpha_{T}, 7.0 TeV, 4.98/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2SUS11022new.png|NLL]] ||OK ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12011|SUS-12-011]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||not available ||YES | NO ||not available ||not yet done <<BR>> -> no experimental result! <<BR>> -> check database entry! ||




=== T2bb ===
([[SmsDictionary#T2bb|T2bb]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13018|SUS-13-018]] <<BR>> (SUS-13-018, 8.0 TeV, 19.40/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T2bbSUS13018new.png|NLL]] ||not so bad, what's with the spike for small M(mother), offshell regions? ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12028|SUS-12-028]] <<BR>> (\alpha_{T}, 8.0 TeV, 11.70/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2bbSUS12028new.png|NLL]] ||looks quite good <<BR>> (see also above) ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13019|SUS-13-019]] <<BR>> (M_{T2}, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T2bbSUS13019new.png|NLL]] ||seems to be quite OK ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-053/|ATLAS-CONF-2013-053]] <<BR>> (ATLAS 2 b + \slash{E}_{T}, 8.0 TeV, 20.10/fb)<<BR>> superseded by: [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-05/|SUSY-2013-05]] ||(None, None)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T2bbATLAS_CONF_2013_053new.png|NLL]] ||no official line available ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-05/|SUSY-2013-05]] <<BR>> (ATLAS 2b, 8.0 TeV, 20.10/fb)<<BR>> supersedes: [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-001/|ATLAS_CONF_2013_001]] ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2bbSUSY_2013_05new.png|NLL]] ||not so bad <<BR>> was there a smoothing of the official curve? <<BR>> what's with small M(mother) < 200GeV ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS11022|SUS-11-022]] <<BR>> (\alpha_{T}, 7.0 TeV, 4.98/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2bbSUS11022new.png|NLL]] ||not very good <<BR>> -> do again with more points ||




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
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/|ATLAS-SUSY-2013-15]] <<BR>> (ATLAS (aysmmetric) stop, 8.0 TeV, 20.30/fb) ||None ||YES | NO ||done with 10000 events <<BR>> [[attachment:T2ttSUSY_2013_15new.png|NLL]] ||not yet done -> no axes, no upper limits! ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-19/|ATLAS-SUSY-2013-19]] <<BR>> (ATLAS stop dilepton, 8.0 TeV, 20.30/fb) ||None ||YES | NO ||done with 10000 events <<BR>> [[attachment:T2ttSUSY_2013_19new.png|NLL]] ||no official line available ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS11030|SUS-11-030]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||None ||NO | NO ||done with 10000 events <<BR>> [[attachment:T2ttSUS11030new.png|NLL]] ||not yet done -> no constraints! ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS11022|SUS-11-022]] <<BR>> (\alpha_{T}, 7.0 TeV, 4.98/fb) ||None ||YES | YES ||done with 10000 events <<BR>> [[attachment:T2ttSUS11022new.png|NLL]] ||not yet done ||




=== T5WW ===
([[SmsDictionary#T5WW|T5WW]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13013|SUS-13-013]] <<BR>> (None, 8.0 TeV, 19.50/fb) ||('massSplitting', 0.2)<<BR>>('massSplitting', 0.5)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T5WW020SUS13013new.png|NLL with massSplitting=0.2]] <<BR>> [[attachment:T5WW050SUS13013new.png|NLL with massSplitting=0.5]] <<BR>> ||both good, off-shell region in case massSplitting=0.2  (check if result is splitted in database) ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/|ATLAS-CONF-2013-007]] <<BR>> (ATLAS SS+b, 8.0 TeV, 20.70 fb-1/fb) ||('M2/M0', 2.0)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T5WWx200ATLAS_CONF_2013_007new.png|NLL with M2/M0=2.0]] <<BR>> ||off-shell region, check database for splitting ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-047/|ATLAS-CONF-2013-047]] <<BR>> (ATLAS hadronic TGQ, 8.0 TeV, 20.30/fb) ||('fixedLSP', 6.00E+01 [GeV])<<BR>>('massSplitting', 0.5)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T5WWLSP060ATLAS_CONF_2013_047new.png|NLL with fixedLSP=6.00E+01 [GeV]]] <<BR>> [[attachment:T5WW050ATLAS_CONF_2013_047new.png|NLL with massSplitting=0.5]] <<BR>> ||both good <<BR>> masSplitting=0.5: off-shellregion, ugly official excl. Line ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-062/|ATLAS-CONF-2013-062]] <<BR>> (ATLAS soft leptons, 8.0 TeV, 20.00/fb) ||('fixedLSP', 6.00E+01 [GeV])<<BR>>('massSplitting', 0.5)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T5WWLSP060ATLAS_CONF_2013_062new.png|NLL with fixedLSP=6.00E+01 [GeV]]] <<BR>> [[attachment:T5WW050ATLAS_CONF_2013_062new.png|NLL with massSplitting=0.5]] <<BR>> ||no official excl. Line ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-089/|ATLAS-CONF-2013-089]] <<BR>> (ATLAS Razor, 8.0 TeV, 20.30/fb) ||('fixedLSP', 6.00E+01 [GeV])<<BR>>('massSplitting', 0.5)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T5WWLSP060ATLAS_CONF_2013_089new.png|NLL with fixedLSP=6.00E+01 [GeV]]] <<BR>> [[attachment:T5WW050ATLAS_CONF_2013_089new.png|NLL with massSplitting=0.5]] <<BR>> ||no official excl. Line ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-04/|SUSY-2013-04]] <<BR>> (ATLAS \ge 7 jets, 8.0 TeV, 20.30/fb) ||('massSplitting', 0.5)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:T5WW050SUSY_2013_04new.png|NLL with massSplitting=0.5]] <<BR>> ||only not tested dots! <<BR>> check database ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/|SUSY-2013-09]] <<BR>> (ATLAS SS+b, 8.0 TeV, 20.30 fb-1/fb)<<BR>> supersedes: [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/|ATLAS-CONF-2013-007]] ||('M2/M0', 2.0)<<BR>>(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T5WWx200SUSY_2013_09new.png|NLL with M2/M0=2.0]] <<BR>> [[attachment:T5WWSUSY_2013_09new.png|NLL]] <<BR>> ||no exclsions <<BR>> check database ||




=== T6bbWW ===
([[SmsDictionary#T6bbWW|T6bbWW]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13011|SUS-13-011]] <<BR>> (leptonic stop, 8.0 TeV, 19.50/fb) ||('massSplitting', 0.75)<<BR>>('massSplitting', 0.25)<<BR>>('massSplitting', 0.5)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T6bbWW075SUS13011new.png|NLL with massSplitting=0.75]] <<BR>> [[attachment:T6bbWW025SUS13011new.png|NLL with massSplitting=0.25]] <<BR>> [[attachment:T6bbWW050SUS13011new.png|NLL with massSplitting=0.5]] <<BR>> ||0.75: good <<BR>> 0.5: there is an off-shell region (check if result is splitted in database) <<BR>> 0.25: not so good, small off-shell region? ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-19/|ATLAS-SUSY-2013-19]] <<BR>> (ATLAS stop dilepton, 8.0 TeV, 20.30/fb) ||('M2/M0', 2.0)<<BR>>('fixedLSP', 1.00E+00 [GeV])<<BR>>('fixedM1', 3.00E+02 [GeV])<<BR>>('fixedM2', 1.06E+02 [GeV])<<BR>>('M2-M1', 1.00E+01 [GeV])<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T6bbWWx200SUSY_2013_19new.png|NLL with M2/M0=2.0]] <<BR>> [[attachment:T6bbWWLSP001SUSY_2013_19new.png|NLL with fixedLSP=1.00E+00 [GeV]]] <<BR>> [[attachment:T6bbWWM1300SUSY_2013_19new.png|NLL with fixedM1=3.00E+02 [GeV]]] <<BR>> [[attachment:T6bbWWC106SUSY_2013_19new.png|NLL with fixedM2=1.06E+02 [GeV]]] <<BR>> [[attachment:T6bbWWD010SUSY_2013_19new.png|NLL with M2-M1=1.00E+01 [GeV]]] <<BR>> ||M2/M0=2: not so good, problems most likely arise from data given by analysis <<BR>> fixedLSP=1: not so bad <<BR>> fixedM1=300:  not so good, problems most likely arise from data given by analysis <<BR>> fixedM2=106: there is an off-shell region (check if result is splitted in database) <<BR>> M2-M1=1: no official exclusionline ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2012-166/|ATLAS-CONF-2012-166]] <<BR>> (ATLAS leptonic stop, 8.0 TeV, 13.00 fb-1/fb)<<BR>> superseded by: [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-037/|ATLAS_CONF_2013_037]] ||('M2/M0', 2.0)<<BR>>('fixedM2', 1.50E+02 [GeV])<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T6bbWWx200ATLAS_CONF_2012_166new.png|NLL with M2/M0=2.0]] <<BR>> [[attachment:T6bbWWC150ATLAS_CONF_2012_166new.png|NLL with fixedM2=1.50E+02 [GeV]]] <<BR>> ||no offical exclusionlins ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-048/|ATLAS-CONF-2013-048]] <<BR>> (ATLAS dileptonic stop, 8.0 TeV, 20.30/fb) ||('M2/M0', 2.0)<<BR>>('fixedLSP', 1.00E+00 [GeV])<<BR>>('fixedM1', 3.00E+02 [GeV])<<BR>>('M2-M1', 1.00E+01 [GeV])<<BR>>('fixedM2', 1.50E+02 [GeV])<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T6bbWWx200ATLAS_CONF_2013_048new.png|NLL with M2/M0=2.0]] <<BR>> [[attachment:T6bbWWLSP001ATLAS_CONF_2013_048new.png|NLL with fixedLSP=1.00E+00 [GeV]]] <<BR>> [[attachment:T6bbWWM1300ATLAS_CONF_2013_048new.png|NLL with fixedM1=3.00E+02 [GeV]]] <<BR>> [[attachment:T6bbWWD010ATLAS_CONF_2013_048new.png|NLL with M2-M1=1.00E+01 [GeV]]] <<BR>> [[attachment:T6bbWWC150ATLAS_CONF_2013_048new.png|NLL with fixedM2=1.50E+02 [GeV]]] <<BR>> ||M2/M0=2: not so good, problems most likely arise from data given by analysis <<BR>> fixedLSP=1: not so bad <<BR>> fixedM1=300: <<BR>> fixedM2=106: not bad (recheck excl.Line) <<BR>> M2-M1=1: not bad ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-037/|ATLAS-CONF-2013-037]] <<BR>> (ATLAS leptonic stop, 8.0 TeV, 20.70 fb-1/fb)<<BR>> supersedes: [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2012-166/|ATLAS_CONF_2012_166]] ||('M2/M0', 2.0)<<BR>>('fixedM2', 1.50E+02 [GeV])<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T6bbWWx200ATLAS_CONF_2013_037new.png|NLL with M2/M0=2.0]] <<BR>> [[attachment:T6bbWWC150ATLAS_CONF_2013_037new.png|NLL with fixedM2=1.50E+02 [GeV]]] <<BR>> ||M2/M0=2: bad, problems most likely arise from data given by analysis fixedM2=150: problems most likely arise from binning, small off-shell region? ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-15/|ATLAS-SUSY-2013-15]] <<BR>> (ATLAS (aysmmetric) stop, 8.0 TeV, 20.30/fb) ||not available ||NO | NO ||not available ||not yet done <<BR>> -> no experimental result! <<BR>> -> check database entry! ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-065/|ATLAS-CONF-2013-065]] <<BR>> (ATLAS dileptonic stop, 8.0 TeV, 20.30/fb) ||('fixedM1', 3.00E+02 [GeV])<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T6bbWWM1300ATLAS_CONF_2013_065new.png|NLL with fixedM1=3.00E+02 [GeV]]] <<BR>> ||there is an off-shell region (check if result is splitted in database) ||




=== T6ttWW ===
([[SmsDictionary#T6ttWW|T6ttWW]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13002|SUS-13-002]] <<BR>> (multilepton, 8.0 TeV, 19.50/fb) ||('fixedLSP', 5.00E+01 [GeV])<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T6ttWWLSP050SUS13002new.png|NLL with fixedLSP=5.00E+01 [GeV]]] <<BR>> ||NEW: looks good ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13008|SUS-13-008]] <<BR>> (None, 8.0 TeV, 19.50/fb) ||('fixedLSP', 5.00E+01 [GeV])<<BR>>('M2/M0', 1.25)<<BR>>('M2/M0', 2.0)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:T6ttWWLSP050SUS13008new.png|NLL with fixedLSP=5.00E+01 [GeV]]] <<BR>> [[attachment:T6ttWWx125SUS13008new.png|NLL with M2/M0=1.25]] <<BR>> [[attachment:T6ttWWx200SUS13008new.png|NLL with M2/M0=2.0]] <<BR>> ||fixedLSP=50: good <<BR>> M2/M0=1.25: off-shell ! <<BR>> M2/M0 = 2.0: off-shell region <<BR>> check database ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13013|SUS-13-013]] <<BR>> (None, 8.0 TeV, 19.50/fb) ||('fixedLSP', 5.00E+01 [GeV])<<BR>>('M2/M0', 1.25)<<BR>>('M2/M0', 2.0)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:T6ttWWLSP050SUS13013new.png|NLL with fixedLSP=5.00E+01 [GeV]]] <<BR>> [[attachment:T6ttWWx125SUS13013new.png|NLL with M2/M0=1.25]] <<BR>> [[attachment:T6ttWWx200SUS13013new.png|NLL with M2/M0=2.0]] <<BR>> ||fixedLSP=50: very good<<BR>> M2/M0=1.25:  off-shell! <<BR>> M2/M0=2.0: off-shell region--> splitt it ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/|ATLAS-CONF-2013-007]] <<BR>> (ATLAS SS+b, 8.0 TeV, 20.70/fb) ||('fixedLSP', 6.00E+01 [GeV])<<BR>>('M2/M0', 2.0)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:T6ttWWLSP060ATLAS_CONF_2013_007new.png|NLL with fixedLSP=6.00E+01 [GeV]]] <<BR>> [[attachment:T6ttWWx200ATLAS_CONF_2013_007new.png|NLL with M2/M0=2.0]] <<BR>> ||fixedLSP=60: good M2/M0=2.0: off-shell? ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-09/|SUSY-2013-09]] <<BR>> (ATLAS SS+b, 8.0 TeV, 20.30/fb)<<BR>> supersedes: [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-007/|ATLAS-CONF-2013-007]] ||('fixedLSP', 6.00E+01 [GeV])<<BR>>('M2/M0', 2.0)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:T6ttWWLSP060SUSY_2013_09new.png|NLL with fixedLSP=6.00E+01 [GeV]]] <<BR>> [[attachment:T6ttWWx200SUSY_2013_09new.png|NLL with M2/M0=2.0]] <<BR>> ||this analysis is not implementet correct in database! ||




([[SmsDictionary#T6ttWWoff|T6ttWWoff]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||There are no valid analyses for this topology ||||||||<style="&quot; &amp; quot;  &amp; amp;  quot;   &amp; amp;  amp;   quot;    &amp; amp;  amp;   amp;    quot;     &amp; amp;  amp;   amp;    amp;     quot;      &amp; amp;  amp;   amp;    amp;     amp;      quot;       &amp; amp;  amp;   amp;    amp;     amp;      amp;       quot;        &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        quot;         &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         quot;          &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          quot;           &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           quot;            &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            quot;             &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             quot;              &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              quot;               &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               quot;                &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                quot;                 &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 quot;                  &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  quot;                   &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   quot;                    &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    quot;                     &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    amp;                     quot;                      &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    amp;                     amp;                      quot;                       &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    amp;                     amp;                      amp;                       quot;                        &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    amp;                     amp;                      amp;                       amp;                        quot;                         &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    amp;                     amp;                      amp;                       amp;                        amp;                         quot;                          &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    amp;                     amp;                      amp;                       amp;                        amp;                         amp;                          quot;                           &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    amp;                     amp;                      amp;                       amp;                        amp;                         amp;                          amp;                           quot;                            &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    amp;                     amp;                      amp;                       amp;                        amp;                         amp;                          amp;                           amp;                            quot;                             &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    amp;                     amp;                      amp;                       amp;                        amp;                         amp;                          amp;                           amp;                            amp;                             quot;                              &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    amp;                     amp;                      amp;                       amp;                        amp;                         amp;                          amp;                           amp;                            amp;                             amp;                              quot;                               &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    amp;                     amp;                      amp;                       amp;                        amp;                         amp;                          amp;                           amp;                            amp;                             amp;                              amp;                               quot;                                &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    amp;                     amp;                      amp;                       amp;                        amp;                         amp;                          amp;                           amp;                            amp;                             amp;                              amp;                               amp;                                quot;                                 &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    amp;                     amp;                      amp;                       amp;                        amp;                         amp;                          amp;                           amp;                            amp;                             amp;                              amp;                               amp;                                amp;                                 quot;text-align:center&amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    amp;                     amp;                      amp;                       amp;                        amp;                         amp;                          amp;                           amp;                            amp;                             amp;                              amp;                               amp;                                amp;                                 quot;                                 &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    amp;                     amp;                      amp;                       amp;                        amp;                         amp;                          amp;                           amp;                            amp;                             amp;                              amp;                               amp;                                quot;                                &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    amp;                     amp;                      amp;                       amp;                        amp;                         amp;                          amp;                           amp;                            amp;                             amp;                              amp;                               quot;                               &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    amp;                     amp;                      amp;                       amp;                        amp;                         amp;                          amp;                           amp;                            amp;                             amp;                              quot;                              &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    amp;                     amp;                      amp;                       amp;                        amp;                         amp;                          amp;                           amp;                            amp;                             quot;                             &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    amp;                     amp;                      amp;                       amp;                        amp;                         amp;                          amp;                           amp;                            quot;                            &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    amp;                     amp;                      amp;                       amp;                        amp;                         amp;                          amp;                           quot;                           &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    amp;                     amp;                      amp;                       amp;                        amp;                         amp;                          quot;                          &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    amp;                     amp;                      amp;                       amp;                        amp;                         quot;                         &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    amp;                     amp;                      amp;                       amp;                        quot;                        &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    amp;                     amp;                      amp;                       quot;                       &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    amp;                     amp;                      quot;                      &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    amp;                     quot;                     &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   amp;                    quot;                    &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  amp;                   quot;                   &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 amp;                  quot;                  &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                amp;                 quot;                 &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               amp;                quot;                &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              amp;               quot;               &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             amp;              quot;              &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            amp;             quot;             &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           amp;            quot;            &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          amp;           quot;           &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          quot;          &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         quot;         &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        quot;        &amp; amp;  amp;   amp;    amp;     amp;      amp;       quot;       &amp; amp;  amp;   amp;    amp;     amp;      quot;      &amp; amp;  amp;   amp;    amp;     quot;     &amp; amp;  amp;   amp;    quot;    &amp; amp;  amp;   quot;   &amp; amp;  quot;  &amp; quot; &quot;"> ||




=== TChiChipmSlepL ===
([[SmsDictionary#TChiChipmSlepL|TChiChipmSlepL]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12022|SUS-12-022]] <<BR>> (weakinos, 8.0 TeV, 9.2/fb)<<BR>> superseded by: [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13006|SUS13006]] ||('massSplitting', 0.95)<<BR>>('massSplitting', 0.5)<<BR>>('massSplitting', 0.05)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:TChiChipmSlepL095SUS12022new.png|NLL with massSplitting=0.95]] <<BR>> [[attachment:TChiChipmSlepL050SUS12022new.png|NLL with massSplitting=0.5]] <<BR>> [[attachment:TChiChipmSlepL005SUS12022new.png|NLL with massSplitting=0.05]] <<BR>> ||very good ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13006|SUS-13-006]] <<BR>> (weakinos, 8.0 TeV, 19.5/fb) ||('massSplitting', 0.95)<<BR>>('massSplitting', 0.5)<<BR>>('massSplitting', 0.05)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:TChiChipmSlepL095SUS13006new.png|NLL with massSplitting=0.95]] <<BR>> [[attachment:TChiChipmSlepL050SUS13006new.png|NLL with massSplitting=0.5]] <<BR>> [[attachment:TChiChipmSlepL005SUS13006new.png|NLL with massSplitting=0.05]] <<BR>> ||very good ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-035/|ATLAS-CONF-2013-035]] <<BR>> (ATLAS trilepton weakinos, 8.0 TeV, 20.7/fb) ||('massSplitting', 0.5)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:TChiChipmSlepL050ATLAS_CONF_2013_035new.png|NLL with massSplitting=0.5]] <<BR>> ||no offical exclusionLine available ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-12/|SUSY-2013-12]] <<BR>> (ATLAS trilepton inc Wh decay, 8.0 TeV, 20.3/fb) ||('massSplitting', 0.5)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:TChiChipmSlepL050SUSY_2013_12new.png|NLL with massSplitting=0.5]] <<BR>> ||no offical exclusionLine available ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12006|SUS-12-006]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||not available ||NO | NO ||not available ||not yet done <<BR>> -> no experimental result! <<BR>> -> check database entry! ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsEXO11045SUS11013,|SUS-11-013]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||not available ||NO | NO ||not available ||not yet done <<BR>> -> no experimental result! <<BR>> -> check database entry! ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12006|SUS-12-006]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||not available ||NO | NO ||not available ||not yet done <<BR>> -> no experimental result! <<BR>> -> check database entry! ||




=== TChiChipmStauL ===
([[SmsDictionary#TChiChipmStauL|TChiChipmStauL]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-028/|ATLAS-CONF-2013-028]] <<BR>> (ATLAS hadronic stau, 8.0 TeV, 20.7/fb) ||('massSplitting', 0.5)<<BR>> ||NO | YES ||done with 10000 events <<BR>> [[attachment:TChiChipmStauL050ATLAS_CONF_2013_028new.png|NLL with massSplitting=0.5]] <<BR>> ||no official exclusionLine available ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-12/|SUSY-2013-12]] <<BR>> (ATLAS trilepton inc Wh decay, 8.0 TeV, 20.3/fb) ||('massSplitting', 0.5)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:TChiChipmStauL050SUSY_2013_12new.png|NLL with massSplitting=0.5]] <<BR>> ||no official exclusionLine available ||


=== TChiWZ New===

([[SmsDictionary#TChiWZ|TChiWZ]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13006|SUS-13-006]] <<BR>> (weakinos, 8.0 TeV, 19.5/fb)||(None, None)<<BR>>||YES | NO||done with 10000 events <<BR>> [[attachment:TChiWZSUS13006new.png|NLL]] <<BR>> ||not yet done||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12022|SUS-12-022]] <<BR>> (weakinos, 8.0 TeV, 9.2/fb)<<BR>> superseded by: [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13006|SUS13006]]||(None, None)<<BR>>||YES | YES||done with 10000 events <<BR>> [[attachment:TChiWZSUS12022new.png|NLL]] <<BR>> ||not yet done||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-12/|SUSY-2013-12]] <<BR>> (ATLAS trilepton inc Wh decay, 8.0 TeV, 20.3/fb)||(None, None)<<BR>>||YES | NO||done with 10000 events <<BR>> [[attachment:TChiWZSUSY_2013_12new.png|NLL]] <<BR>> ||not yet done||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-11/|SUSY-2013-11]] <<BR>> (ATLAS dilepton, 8.0 TeV, 20.3/fb)||(None, None)<<BR>>||YES | NO||done with 10000 events <<BR>> [[attachment:TChiWZSUSY_2013_11new.png|NLL]] <<BR>> ||not yet done||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-035/|ATLAS-CONF-2013-035]] <<BR>> (ATLAS trilepton weakinos, 8.0 TeV, 20.7/fb)||(None, None)<<BR>>||YES | YES||done with 10000 events <<BR>> [[attachment:TChiWZATLAS_CONF_2013_035new.png|NLL]] <<BR>> ||not yet done||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12006|SUS-12-006]] <<BR>> (None, 7.0 TeV, 4.98/fb)||not available||NO | NO||no axes||not yet done -> no constraints!||
||[[None|SUS-12-006]] <<BR>> (None, 7.0 TeV, 4.98/fb)||not available||NO | NO||not available||not yet done <<BR>> -> no experimental result! <<BR>> -> check database entry!||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsEXO11045SUS11013,|SUS-11-013]] <<BR>> (None, 7.0 TeV, 4.98/fb)||not available||NO | NO||not available||not yet done <<BR>> -> no experimental result! <<BR>> -> check database entry!||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12006|SUS-12-006]] <<BR>> (None, 7.0 TeV, 4.98/fb)||not available||NO | NO||not available||not yet done <<BR>> -> no experimental result! <<BR>> -> check database entry!||



=== TChiWZ ===
([[SmsDictionary#TChiWZ|TChiWZ]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12022|SUS-12-022]] <<BR>> (weakinos, 8.0 TeV, 9.20/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:TChiWZSUS12022new.png|LO * 1.2]] ||not so bad, but a single allowed point in the excluded region ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-11/|SUSY-2013-11]] <<BR>> (ATLAS dilepton, 8.0 TeV, 20.30/fb) ||(None, None)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:TChiWZSUSY_2013_11new.png|LO * 1.2]] ||not yet done ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsEXO11045SUS11013,|SUS-11-013]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||not available ||NO | NO ||not available ||not yet done <<BR>> -> no experimental result! <<BR>> -> check database entry! ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12006|SUS-12-006]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||not available ||NO | NO ||not available ||not yet done <<BR>> -> no experimental result! <<BR>> -> check database entry! ||
||[[None|SUS-12-006]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||not available ||NO | NO ||not available ||not yet done <<BR>> -> no experimental result! <<BR>> -> check database entry! ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12006|SUS-12-006]] <<BR>> (None, 7.0 TeV, 4.98/fb) ||not available ||NO | NO ||done with 10000 events <<BR>> [[attachment:TChiWZSUS12006COMBnew.png|LO * 1.2]] ||not yet done -> no constraints! ||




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




=== TCHiWH ===
([[SmsDictionary#TChiWH|TChiWH]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS14002|SUS-14-002]] <<BR>> (ew higgs, 8.0 TeV, 19.5/fb) ||(None, None)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:TChiWHSUS14002new.png|NLL]] <<BR>> ||no limit_histo ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13006|SUS-13-006]] <<BR>> (weakinos, 8.0 TeV, 19.5/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:TChiWHSUS13006new.png|NLL]] <<BR>> ||not yet done ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13017|SUS-13-017]] <<BR>> (ew higgs, 8.0 TeV, 19.5/fb)<<BR>> superseded by: [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS14002|SUS14002]] ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:TChiWHSUS13017new.png|NLL]] <<BR>> ||not yet done ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-12/|SUSY-2013-12]] <<BR>> (ATLAS trilepton inc Wh decay, 8.0 TeV, 20.3/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:TChiWHSUSY_2013_12new.png|NLL]] <<BR>> ||not yet done ||




=== TSlepSlep ===
([[SmsDictionary#TSlepSlep|TSlepSlep]])
||'''Analysis  <<BR>>  (√s,lum)''' ||'''mass parametrization''' ||'''published data | checked''' ||'''plot''' ||'''comment''' ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS12022|SUS-12-022]] <<BR>> (weakinos, 8.0 TeV, 9.20/fb)<<BR>> superseded by: [[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13006|SUS13006]] ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:TSlepSlepSUS12022new.png|LO * 1.2]] <<BR>> ||NEW: only light lefthandt sleptons ||
||[[https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13006|SUS-13-006]] <<BR>> (weakinos, 8.0 TeV, 19.50/fb) ||(None, None)<<BR>> ||YES | NO ||done with 10000 events <<BR>> [[attachment:TSlepSlepSUS13006new.png|LO * 1.2]] <<BR>> ||NEW: only light lefthanded sleptons ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CONFNOTES/ATLAS-CONF-2013-049/|ATLAS-CONF-2013-049]] <<BR>> (ATLAS OS e/\mu, 8.0 TeV, 20.30/fb) ||(None, None)<<BR>> ||YES | YES ||done with 10000 events <<BR>> [[attachment:TSlepSlepATLAS_CONF_2013_049new.png|LO * 1.2]] <<BR>> ||looks quite good <<BR>> (see also above) ||
||[[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/SUSY-2013-11/|SUSY-2013-11]] <<BR>> (ATLAS dilepton, 8.0 TeV, 20.30/fb) ||(None, None)<<BR>> ||NO | NO ||done with 10000 events <<BR>> [[attachment:TSlepSlepSUSY_2013_11new.png|LO * 1.2]] <<BR>> ||looks quite good ||




----
