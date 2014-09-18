=== how to read this: ===
 . "OK" means the value or plot in the database is up to date and can be found on PhysicsResultsSUS
 . "NA" means that there is no line for this information available in the info.txt, followed by "OK" the data is also not available on PhysicsResultsSUS
 . "no entry" means that there is a line reserved for, for example "publishedData", but it contains no value (just blanks)
 . ">" means that the left hand side is the name of the plot/topology in the database while the right hand side is the name for the same plot on PhysicsResultsSUS
 . i hope the remaining notes are self-explanatory
 . changes in database indicated by "-> corrected in convert.py" are not yet available on the server, but should be by next week (written on 12. Sept 2014)

=== what to do: ===
 . if lines are missing, please add them, so that every info.txt has the following content:
  . - sqrts: turn into string and add unit?    <<BR>> - lumi: turn into string and add unit?    <<BR>> - pas:    <<BR>> - published data: True/False    <<BR>> - axes:    <<BR>> - constraint:  one line for every topology  <<BR>> - condition:  one line for every topology  <<BR>>  - fuzzycondition:  one line for every topology  <<BR>>  - category:  one line for every topology  <<BR>> - checked:  ("not yet assigned" ?)  <<BR>> - lastUpdate: JJJJ/MM/DD    <<BR>> - private: True/False or yes/no or 1/0    <<BR>> - prettyname: (use the PAS )   <<BR>> - limit_unit:  (do we want this?)  <<BR>>

 . optional fields:
  . - arxiv:    <<BR>> - publication:  <<BR>> - URL:    <<BR>> - comment:    <<BR>> - contact:   <<BR>> - superseded_by:   <<BR>> - supersedes:    <<BR>>

 . if you find the following:
  . - journal -> change to publication    <<BR>> - private_topologies -> for the moment let's ignore this    <<BR>> - x: -> can be removed, old stuff    <<BR>> - dictionary: -> can be removed, old stuff     <<BR>>

 . what about these guys:
  . - figures    <<BR>> - order    <<BR>> - requires    <<BR>> - missing    <<BR>> - bibtex    <<BR>>

----------
== ATLAS8TeV ==
ATLAS_CONF_2012_105:

 * ss : 8 OK
 * lumi: 5.8 OK
 * pas: ATLAS-CONF-2012-105 OK
 * arxiv: not available -> use CDS entry instead?
 * contact: entry: ?
 * URL: OK
 * axes: OK
 * checked: OK
 * lastUpdate: 2014/09/16 -> added to info.txt
 * superseded_by: -> added to info.txt
 * supersedes: -> added to info.txt
 * publisheddata: False --> added to info.txt
 * orig:<<BR>>no digital data for limitHisto available, but there is a T1ttt.txt file with limitHisto infos in the orig. Where they are from? <<BR>> no digital data for Exclusionline available (exclusionline in sms.root pruduced by our one, not reproducible

----
ATLAS_CONF_2012_166:

 * ss : 8.00 TeV OK
 * lumi: 13.00 fb-1 OK
 * pas: ATLAS-CONF-2012-166 OK
 * arxiv: not available -> use CDS entry instead?
 * contact: entry: ?
 * URL: OK
 * axes: OK
 * checked: OK
 * lastUpdate: 2014/09/16 -> added to info.txt
 * superseded_by: ATLAS_2013_037 ok
 * supersedes: -> added to info.txt
 * publisheddata: False --> added to info.txt
 * comment: "" added to info.txt
 * orig:<<BR>>no digital data for limitHisto or ExclusionLines available (Data for limitHisto in orig, where are they from?)

----
ATLAS_CONF_2013_001:

----
ATLAS_CONF_2013_007:

----
ATLAS_CONF_2013_024:

----
ATLAS_CONF_2013_025:

----
ATLAS_CONF_2013_028:

----
ATLAS_CONF_2013_035:

----
ATLAS_CONF_2013_036:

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
 * superseded_by: SUSY_2013_15 added to info.txt
 * supersedes: -> ATLAS_CONF_2013_037 added to info.txt
 * publisheddata: False --> added to info.txt
 * comment: "" added to info.txt
 * orig:<<BR>>no digital data for limitHisto or ExclusionLines available (Data for limitHisto and exclusionLine in orig, where are they from?)

----
----------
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
 * orig: <<BR>> histos online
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
 * orig: <<BR>> histos online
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
 * orig: <<BR>> histos online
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
 * orig: histos online
 * checked: OK
 * comment: T5WWLSP060 and T6WWLSP060 originally have xvalue on y-axes, changed by us to M2
 * lastUpdate: 2014/09/18 -> added to info.txt
 * prettyname: OK
 __________________

----

== 8TEV ==
----------
SUS12017:

 * ss : 8 OK
 * lumi: 10.5 OK
 * pas: SUS-12-017 OK
 * arxiv: OK
 * publication: OK
 * URL: WRONG -> corrected in convert.py
 * publishedData: NA
 * axes: OK
 * orig:
  . two histograms in in sms.root, more available on PhysicsResultsSUS
  . same for exclusion lines (although model A1/ model B! etc...)
  . in /orig T1ttt_lipstick.C has no match on PhysicsResultsSUS
  . in /orig T1ttt_!LimitsOnCarpet.C has no match on PhysicsResultsSUS
  . T1tt_!AcceptanceCarpet.root > fig10a
  . no .C or .root files on PhysicsResultsSUS!, just .pdf and .png

----
SUS12018:

 * ss:8 OK
 * lumi: 4.04 OK
 * pas: OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: OK
 * publishedData: NA
 * axes: NA
 * orig:
  . no data in /orig, no sms.root

----
SUS12022:

 * ss:8 OK
 * lumi: 9.2 OK
 * pas: SUS-12-022 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: OK
 * publishedData: True (?)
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
SUS12024:

 * ss:8 OK
 * lumi:19.4 OK
 * pas:SUS-12-024 OK
 * arxiv: OK
 * publication: OK
 * URL: OK
 * publishedData: True OK
 * axes: OK
 * orig:
  . limit_t5ttttlsp050 > t5ttttra2bxsec OK
  . limit_t1bbbb > t1bbbb_exclusions_corrected OK
  . limit_t1tttt > t1tttt_exclusions_corrected OK
  . limit_t5ttttm11000 > t1r1rra2vxsec OK
  . two additional plots available on PhysicsResultsSUS

----
SUS12026: ?updated with more data above?

 * ss:8 OK
 * lumi: 9.2 OK
 * pas: SUS-12-026 OK
 * arxiv: NA OK
 * publication: NA
 * URL: OK
 * publishedData: True OK
 * axes: OK
 * orig:
  . expectedlimit_t1tttt > curve_t1tttt_overlay_expected OK
  . approved_contours_T1tttt.root from /orig is not available on PhysicsResultsSUS
  . Limit_T1tttt.root OK (available on PhysicsResultsSUS and in /orig)

----
SUS12028:

 * ss: 8 OK
 * lumi: 11.7 OK
 * pas: SUS-12-028 OK
 * arxiv: OK
 * publication: OK
 * URL: OK
 * publishedData: True OK
 * axes:
 * orig:
  . all plots are smoothened on PhysicsResultsSUS
  . limit_t2bb > t2bb OK
  . limit_t1bbbb > t1bbbb OK
  . limit_t1tttt > t1tttt OK (edge in theory line is corrected on PhysicsResultsSUS)
  . limit_t1 > t1 OK
  . limit_t2tt > t2tt OK
  . expectedlimitp1_t2 > t2 OK

----
SUS13002:

 * ss: 8 OK
 * lumi: 19.5 OK
 * pas: SUS-13-002 OK
 * arxiv: NA ->http://arxiv.org/abs/1404.5801 added to convert.py
 * publication: NA / accepted by PRD
 * URL: OK
 * publishedData: True OK
 * axes: OK
 * orig:
  . expectedlimit_t1tttt > curve_t1tttt_overlay_observed OK
  . expectedlimit_t6ttwwlsp050 > curve_t6ttww_overlay_observed OK

----
SUS13004: !!!update above in SUS-14-011

 * ss: 8 OK
 * lumi: 19.3 OK
 * pas: SUS-13-004 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: OK
 * publishedData: True OK
 * axes: OK
 * orig:
  . expectedlimitp1_t1bbbb > t1bbbbrazorxsec OK
  . expectedlimitp1_t1tttt > t1ttttrazorxsec OK
  . expectedlimitp1_t2tt > t2ttrazorxsec OK

----
SUS13006:

 * ss: 8 OK
 * lumi: 19.5 OK
 * pas: SUS-13-006 OK
 * arxiv: NA -> http://arxiv.org/abs/1405.7570 added to convert.py
 * publication: NA / accepted by EPJC
 * URL: OK
 * publishedData: True OK
 * axes: wrong order -> changed in convert.py
 * orig:
  . plots ok

----
SUS13007:

 * ss: 8 ok
 * lumi: 19.3 OK
 * pas: SUS-13-007 OK
 * arxiv: OK
 * publication: OK
 * URL: OK
 * publishedData: True ??
 * axes: OK
 * orig:
  . efficiency_T1tttt > combLimit_T1tttt_b.pdf EL Ok, but different histo on PhysicsResultsSUS
  . new plots and EL on PhysicsResultsSUS available

----
SUS13007LS:

 * no PhysicsResultsSUS entry

----
SUS13008:

 * ss: 8 OK
 * lumi: 19.5 OK
 * pas: SUS-13-008 OK
 * arxiv: no entry OK
 * publication: no entry OK
 * URL: OK
 * publishedData: True ??
 * axes: OK (?) LSP050 ?
 * orig:
  . expectedlimit_t7btbtwwm3150 > T71503lbXSEC
  . expectedlimit_t6ttwwx125 > T6x083lbXSEC
  . expectedlimit_t6bbzzd110 > T6bbZZXSEC
  . expectedlimit_t7btbtwwm3300 > T73003lbXSEC
  . expectedlimit_t6ttwwlsp050 > T63lbXSEC changed
  . expectedlimit_t5ttttlsp050 > T53lbXSEC
  . expectedlimit_t1tttt > T13lbXSEC
  . expectedlimit_t6ttwwx200 > T6x053lbXSEC
  . expectedlimit_t1ttttpieter not available on PhysicsResultsSUS, but in /orig

----
SUS13009:

 * ss: 8 OK
 * lumi: 19.7 OK
 * pas: SUS-13-009 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: OK
 * publishedData: NA ??
 * axes: OK
 * orig:
  . expectedlimit_t2fvttcc > limits_stopDM
  . looks different, but OK according to VM

----
SUS13011:

 * ss: 8 OK
 * lumi: 19.5 OK
 * pas: SUS-13-011 OK
 * arxiv: OK
 * publication: OK
 * URL: OK
 * publishedData: True ??
 * axes: changed order in convert.py
 * orig:
  . limit_t6bbww075 > fig10d error lines missing
  . limit_t2tt > fig10a changed  (+ additional right handed top)
  . limit_t6bbww025 > fig10b error lines
  . limit_t6bbww050 > fig10c limit_t6... has line which is not available on PhysicsResultsSUS

----
SUS13012:

 * ss: 8 OK
 * lumi: 19.5 OK
 * pas: SUS-13-012 OK
 * arxiv: OK
 * publication: OK
 * URL: OK
 * publishedData: NA
 * axes: OK
 * orig:
  . expectedlimit_t1tttt > fig_7c EL changed
  . expectedlimit_t2 > fig_7a EL changed (cut off)
  . expectedlimit_t1 > fig_7b empty area in hist ?
  . additional SUS13012_!XsecLimits_T5VV.root available on PhysicsResultsSUS

----
SUS13013:

 * ss: 8 OK
 * lumi: 19.5 OK
 * pas: SUS-13-013 OK
 * arxiv: OK
 * publication: OK
 * URL: OK
 * publishedData: False OK
 * axes: two entries ... which ordering?
 * orig:
  . expectedlimit_t7btbtwwm3150 unable to compare
  . expectedlimit_t6ttwwx125 unable to compare
  . expectedlimit_t5ww020 > figure7_c1a OK, smoothened on PhysicsResultsSUS
  . expectedlimit_t7btbtwwm3300 unable to compare
  . expectedlimit_T1tttt > Figure5_A1 OK
  . expectedlimit_t5ww050 > Figure7_C1b OK
  . unable to compare remaining 3 plots

----
SUS13014:

 * ss: 8 OK
 * lumi: 19.5 FALSE (19.7 -> changed in convert.py)
 * pas: SUS-13-014 OK
 * arxiv: OK
 * publication: OK
 * URL: OK
 * publishedData: True
 * axes: no entries
 * orig:
  . limit_??? (sic) > Excl_bin3_met-cs OK, but name should be changed

----
SUS13015:

 * ss: 8 OK
 * lumi: 19.4 OK
 * pas: SUS-13-015 OK
 * arxiv: no entry OK
 * publication: no entry / OK
 * URL: OK
 * publishedData: NA
 * axes: OK
 * orig:
  . limit_t2tt > t2tt_alt_combined_all_fulltoysxsec EL is cut off

----
SUS13016:

 * ss: 8 OK
 * lumi: 19.7 Ok
 * pas: SUS-13-016 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: OK
 * publishedData: True OK
 * axes: OK
 * orig:
  . limit_t1tttt > xsex_contann_n4b2y1_exp-obs-madb_smoothnew_mad3fg OK

----
SUS13017:

 * ss: 8 OK
 * lumi: 19.5 OK
 * pas: SUS-13-017 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: OK
 * publishedData: True OK
 * axes: OK
 * orig:
  . limit_tchichipmhw > exclusion_wino2d_dow-jg-rg OK

----
SUS13018:

 * ss: 8 OK
 * lumi: 19.4 OK
 * pas: SUS-13-018 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: OK
 * publishedData: True OK
 * axes: OK
 * orig:
  . expectedlimit_t2bb > t2bbxsec OK

----
SUS13019:

 * ss: 8 OK
 * lumi: 19.5 OK
 * pas: SUS-13-019 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: OK
 * publishedData: True ??
 * axes: OK
 * orig:
  . limit_t1bbbb > t1bbbb_mt2_xsec OK
  . limit_t1 > t1qqqq_mt2_interpolated_xsec hole in histogram?
  . limit_t2 + limit_t2_onesq > t2qq_mt2_xsec OK
  . limit_t5whd200 > t5wh_ultimate_xsec OK, but has additional 2sigma line
  . limit_t2bb > t2bb_mt2_xsec OK, 2sigma
  . limit_t1tttt > t1tttt_mt2_xsec OK
  . limit_t2tt > t2tt_mt2_smooth_xsec OK

----
SUS13021:

 * ss: 8 OK
 * lumi: 19.5 OK
 * pas: SUS-13-021 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: OK
 * publishedData: True -> ??
 * axes: OK
 * orig:
  . hist looks OK, but no EL although one is available on PhysicsResultsSUS

----
SUS13022:

 * ss: 8 OK
 * lumi: 19.5 OK
 * pas: SUS-13-022 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: wrong -> changed in convert.py
 * publishedData: False OK
 * axes: NA
 * orig:
  . /orig is empty, no data available on PhysicsResultsSUS

----
SUS13024:

 * ss: 8 OK
 * lumi: 19.5 OK
 * pas: SUS-13-024 OK
 * arxiv: OK
 * publication: OK
 * URL: wrong -> changed in convert.py
 * publishedData: True OK
 * axes: OK
 * orig:
  . expectedlimit_t6tthhd175 > fig5a_sub1 OK
  . expectedlimit_t6ttzzd175 > fig5brangeleft Ok
  . both plots from "alternative version of plots with limits on susy parameters", new plots available under "interpretation for individual channels" on PhysicsResultsSUS

----
SUS14002:

 * ss: 8 OK
 * lumi: 19.5 OK
 * pas: SUS-14-002 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: wrong -> changed in convert.py
 * publishedData: False OK
 * axes: OK
 * orig:
  . no hist in sms.py, although one is available with ELs on PhysicsResultsSUS!! ("exclusion_wino2d_ab-dme-dmm-dow-jg-rg-overlay_observed")

----
SUS14011:

 * ss: 8 OK
 * lumi: 19.3 FALSE -> changed in convert.py
 * pas: SUS-14-011 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: wrong ->  changed in convert.py
 * publishedData: False
 * axes: -> changed order in convert.py
 * orig:
  . no histograms in sms.root, just EL although full plots with histogram available on PhysicsResultsSUS

== 2011 ==
----------
SUS11003:

 * ss: 7 OK
 * lumi: 1.1 OK
 * pas: SUS-11-003 OK
 * arxiv: OK
 * publication: OK
 * URL: OK
 * publishedData: NA
 * axes: NA
 * orig:
  . limit_T1 > h_limit_T1_alphaT OK
  . limit_T1 > h_limit_T2_alphaT OK
  . limit_T5ZZ > h_limit_T5zz_alphaT_limit OK
  . efficiency_T5ZZ > h_eff_T5zz_alphaT_efficiency OK
  . two more efficiency maps available on !PhysicsResults (not in sms.root)

----
SUS11004: Updated with full 2011 data and published (see above)

 * ss: 7 OK
 * lumi: 1.1 OK
 * pas: SUS-11-004 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: OK
 * publishedData: NA
 * axes: NA
 * orig:
  . limit_T1 > h_limitRA2_T1_best OK
  . limit_T2 > h_limitRA2_T2_best OK
  . limit_T5zz > h_limitR2_T5zz_best OK
  . efficiency maps from sms.root cannot be found on !PhysicsResults

----
SUS11005: Updated with full 2011 data and published (see above)

 * ss: 7 OK
 * lumi: 1.1 OK
 * pas: SUS-11-005 OK
 * arxiv: NA OK
 * publication: NA OK
 * URL: OK
 * publishedData: NA
 * axes: NA
 * orig:
  . limit_T1bbbb > h_limit_MT2b_T1bbbb OK
  . efficiency_T1bbbb > h_eff_MT2b_T1bbbb OK

----
SUS11006:

 * ss: 7 OK
 * lumi: 1.1 OK
 * pas: SUS-11-006
 * arxiv: NA OK
 * publication: NA OK
 * URL: OK
 * publishedData: NA
 * axes: NA
 * orig:
  . limit_T1bbbb > bestUL_T1bbbb_officialCLsCustom OK
  . limit_T1tttt > h_limit_T1tttt EL changed!
  . efficiency_T1bbbb > effAtBestUL_T1bbbb_officialCLsCustom OK
  . efficiency_T1tttt > h_eff_RA2b_best_T1tttt OK
  . bestsel_T1bbbb > bestSelection_T1bbbb_officialCLsCustom OK
  . bestsel_T1tttt > h_eff_RA2b_best_T1tttt_sel OK

----
SUS11010: Updated with full 2011 data and published (see above) -> PhysicsResultsSUS110105fb

 * ss: 7 OK
 * lumi: 1.1 Wrong
 * pas: SUS-11-010
 * arxiv: NA Wrong
 * publication: NA Wrong
 * URL: OK, but updated version exists on !PhysicsResults
 * publishedData: NA
 * axes: NA
 * orig:
  . limit_T1tttt > xSec_T1tttt_SS OK
  . new plots available on PhysicsResultsSUS11010 and PhysicsResultsSUS110105fb
