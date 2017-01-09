#acl +DeveloperGroup:read,write,revert -All:write +All:read Default 

= SMS dictionary =
This page intends to collect information about how we map the SModelS description of 
events onto the Tx nomenclature. It has been created with the 
[[http://smodels.hephy.at/gitweb/?p=smodels-utils.git;a=blob;f=bin/smsDictionary.py;h=25451211ccf1d38e98c34b9d42e44deb39c6d6ea;hb=refs/heads/develop|smsDictionary.py]] tool. 

The list has been created from the database version 1.1.0 (Silvester 2016).

There is also a ListOfAnalyses.

||<#EEEEEE:> '''#''' ||<#EEEEEE:> '''Tx''' ||<#EEEEEE:> '''Topology''' ||<#EEEEEE:> '''Graph''' ||
||1||<:>'''T1'''<<Anchor(T1)>>||`[[[jet,jet]],[[jet,jet]]]`||{{http://smodels.hephy.at/feyn/T1_feyn.png||width="150"}}||
||2||<:>'''T1bbbb'''<<Anchor(T1bbbb)>>||`[[[b,b]],[[b,b]]]`||{{http://smodels.hephy.at/feyn/T1bbbb_feyn.png||width="150"}}||
||3||<:>'''T1bbbt'''<<Anchor(T1bbbt)>>||`[[[b,b]],[[b,t]]]`||{{http://smodels.hephy.at/feyn/T1bbbt_feyn.png||width="150"}}||
||4||<:>'''T1bbqq'''<<Anchor(T1bbqq)>>||`[[[b,b]],[[jet,jet]]]`||{{http://smodels.hephy.at/feyn/T1bbqq_feyn.png||width="150"}}||
||5||<:>'''T1bbtt'''<<Anchor(T1bbtt)>>||`[[[b,b]],[[t+,t-]]]`||{{http://smodels.hephy.at/feyn/T1bbtt_feyn.png||width="150"}}||
||6||<:>'''T1btbt'''<<Anchor(T1btbt)>>||`[[[b,t]],[[b,t]]]`||{{http://smodels.hephy.at/feyn/T1btbt_feyn.png||width="150"}}||
||7||<:>'''T1btqq'''<<Anchor(T1btqq)>>||`[[[b,t]],[[jet,jet]]]`||{{http://smodels.hephy.at/feyn/T1btqq_feyn.png||width="150"}}||
||8||<:>'''T1bttt'''<<Anchor(T1bttt)>>||`[[[b,t]],[[t+,t-]]]`||{{http://smodels.hephy.at/feyn/T1bttt_feyn.png||width="150"}}||
||9||<:>'''T1qqtt'''<<Anchor(T1qqtt)>>||`[[[jet,jet]],[[t+,t-]]]`||{{http://smodels.hephy.at/feyn/T1qqtt_feyn.png||width="150"}}||
||10||<:>'''T1tttt'''<<Anchor(T1tttt)>>||`[[[t,t]],[[t,t]]]`||{{http://smodels.hephy.at/feyn/T1tttt_feyn.png||width="150"}}||
||11||<:>'''T1ttttoff'''<<Anchor(T1ttttoff)>>||`[[[b,W,b,W]],[[b,W,b,W]]]`||{{http://smodels.hephy.at/feyn/T1ttttoff_feyn.png||width="150"}}||
||12||<:>'''T2'''<<Anchor(T2)>>||`[[[jet]],[[jet]]]`||{{http://smodels.hephy.at/feyn/T2_feyn.png||width="150"}}||
||13||<:>'''T2bb'''<<Anchor(T2bb)>>||`[[[b]],[[b]]]`||{{http://smodels.hephy.at/feyn/T2bb_feyn.png||width="150"}}||
||14||<:>'''T2bbWW'''<<Anchor(T2bbWW)>>||`[[[b,W]],[[b,W]]]`||{{http://smodels.hephy.at/feyn/T2bbWW_feyn.png||width="150"}}||
||15||<:>'''T2bbWWoff'''<<Anchor(T2bbWWoff)>>||`[[[b,mu,nu]],[[b,jet,jet]]]`||{{http://smodels.hephy.at/feyn/T2bbWWoff_feyn.png||width="150"}}||
||16||<:>'''T2bt'''<<Anchor(T2bt)>>||`[[[b]],[[t]]]`||{{http://smodels.hephy.at/feyn/T2bt_feyn.png||width="150"}}||
||17||<:>'''T2cc'''<<Anchor(T2cc)>>||`[[[c]],[[c]]]`||{{http://smodels.hephy.at/feyn/T2cc_feyn.png||width="150"}}||
||18||<:>'''T2tt'''<<Anchor(T2tt)>>||`[[[t]],[[t]]]`||{{http://smodels.hephy.at/feyn/T2tt_feyn.png||width="150"}}||
||19||<:>'''T2ttoff'''<<Anchor(T2ttoff)>>||`[[[b,W]],[[b,W]]]`||{{http://smodels.hephy.at/feyn/T2ttoff_feyn.png||width="150"}}||
||20||<:>'''T5WW'''<<Anchor(T5WW)>>||`[[[jet,jet],[W]],[[jet,jet],[W]]]`||{{http://smodels.hephy.at/feyn/T5WW_feyn.png||width="150"}}||
||21||<:>'''T5WWoff'''<<Anchor(T5WWoff)>>||`[[[jet,jet],[jet,jet]],[[jet,jet],[jet,jet]]]`||{{http://smodels.hephy.at/feyn/T5WWoff_feyn.png||width="150"}}||
||22||<:>'''T5ZZ'''<<Anchor(T5ZZ)>>||`[[[jet,jet],[Z]],[[jet,jet],[Z]]]`||{{http://smodels.hephy.at/feyn/T5ZZ_feyn.png||width="150"}}||
||23||<:>'''T5ZZoff'''<<Anchor(T5ZZoff)>>||`[[[jet,jet],[jet,jet]],[[jet,jet],[jet,jet]]]`||{{http://smodels.hephy.at/feyn/T5ZZoff_feyn.png||width="150"}}||
||24||<:>'''T5bbbb'''<<Anchor(T5bbbb)>>||`[[[b],[b]],[[b],[b]]]`||{{http://smodels.hephy.at/feyn/T5bbbb_feyn.png||width="150"}}||
||25||<:>'''T5bbbt'''<<Anchor(T5bbbt)>>||`[[[b],[b]],[[b],[t]]]`||{{http://smodels.hephy.at/feyn/T5bbbt_feyn.png||width="150"}}||
||26||<:>'''T5btbt'''<<Anchor(T5btbt)>>||`[[[b],[t]],[[b],[t]]]`||{{http://smodels.hephy.at/feyn/T5btbt_feyn.png||width="150"}}||
||27||<:>'''T5tbtb'''<<Anchor(T5tbtb)>>||`[[[t],[b]],[[t],[b]]]`||{{http://smodels.hephy.at/feyn/T5tbtb_feyn.png||width="150"}}||
||28||<:>'''T5tbtt'''<<Anchor(T5tbtt)>>||`[[[t],[b]],[[t+],[t-]]]+`<<BR>>`[[[t],[b]],[[t-],[t+]]]`||{{http://smodels.hephy.at/feyn/T5tbtt_feyn.png||width="150"}}||
||29||<:>'''T5tctc'''<<Anchor(T5tctc)>>||`[[[t],[jet]],[[t],[jet]]]`||{{http://smodels.hephy.at/feyn/T5tctc_feyn.png||width="150"}}||
||30||<:>'''T5tttt'''<<Anchor(T5tttt)>>||`[[[t],[t]],[[t],[t]]]`||{{http://smodels.hephy.at/feyn/T5tttt_feyn.png||width="150"}}||
||31||<:>'''T5ttttoff'''<<Anchor(T5ttttoff)>>||`[[[b,W],[b,W]],[[b,W],[b,W]]]`||{{http://smodels.hephy.at/feyn/T5ttttoff_feyn.png||width="150"}}||
||32||<:>'''T6WW'''<<Anchor(T6WW)>>||`[[[jet],[W]],[[jet],[W]]]`||{{http://smodels.hephy.at/feyn/T6WW_feyn.png||width="150"}}||
||33||<:>'''T6WWoff'''<<Anchor(T6WWoff)>>||`[[[jet],[jet,jet]],[[jet],[jet,jet]]]`||{{http://smodels.hephy.at/feyn/T6WWoff_feyn.png||width="150"}}||
||34||<:>'''T6ZZtt'''<<Anchor(T6ZZtt)>>||`[[[Z],[t]],[[Z],[t]]]`||{{http://smodels.hephy.at/feyn/T6ZZtt_feyn.png||width="150"}}||
||35||<:>'''T6bbWW'''<<Anchor(T6bbWW)>>||`[[[b],[W]],[[b],[W]]]`||{{http://smodels.hephy.at/feyn/T6bbWW_feyn.png||width="150"}}||
||36||<:>'''T6bbWWoff'''<<Anchor(T6bbWWoff)>>||`[[[b],[L,nu]],[[b],[jet,jet]]]`||{{http://smodels.hephy.at/feyn/T6bbWWoff_feyn.png||width="150"}}||
||37||<:>'''T6ttWW'''<<Anchor(T6ttWW)>>||`[[[t],[W]],[[t],[W]]]`||{{http://smodels.hephy.at/feyn/T6ttWW_feyn.png||width="150"}}||
||38||<:>'''T6ttWWoff'''<<Anchor(T6ttWWoff)>>||`[[[t],[L,nu]],[[t],[jet,jet]]]`||{{http://smodels.hephy.at/feyn/T6ttWWoff_feyn.png||width="150"}}||
||39||<:>'''TChiChiSlepSlep'''<<Anchor(TChiChiSlepSlep)>>||`[[[e+],[e-]],[[e+],[e-]]]+`<<BR>>`[[[e-],[e+]],[[e-],[e+]]]+`<<BR>>`[[[e+],[e-]],[[e-],[e+]]]+`<<BR>>`[[[mu+],[mu-]],[[mu+],[mu-]]]+`<<BR>>`[[[mu-],[mu+]],[[mu-],[mu+]]]+`<<BR>>`[[[mu+],[mu-]],[[mu-],[mu+]]]+`<<BR>>`[[[e+],[e-]],[[mu+],[mu-]]]+`<<BR>>`[[[e-],[e+]],[[mu-],[mu+]]]+`<<BR>>`[[[e+],[e-]],[[mu-],[mu+]]]`||{{http://smodels.hephy.at/feyn/TChiChiSlepSlep_feyn.png||width="150"}}||
||40||<:>'''TChiChipmSlepL'''<<Anchor(TChiChipmSlepL)>>||`[[[L],[L]],[[L],[nu]]]+`<<BR>>`[[[L],[L]],[[nu],[L]]]`||{{http://smodels.hephy.at/feyn/TChiChipmSlepL_feyn.png||width="150"}}||
||41||<:>'''TChiChipmSlepStau'''<<Anchor(TChiChipmSlepStau)>>||`[[[L],[L]],[[nu],[ta]]]`||{{http://smodels.hephy.at/feyn/TChiChipmSlepStau_feyn.png||width="150"}}||
||42||<:>'''TChiChipmStauL'''<<Anchor(TChiChipmStauL)>>||`[[[ta],[ta]],[[nu],[ta]]]+`<<BR>>`[[[ta],[ta]],[[ta],[nu]]]`||{{http://smodels.hephy.at/feyn/TChiChipmStauL_feyn.png||width="150"}}||
||43||<:>'''TChiChipmStauStau'''<<Anchor(TChiChipmStauStau)>>||`[[[ta],[ta]],[[nu],[ta]]]`||{{http://smodels.hephy.at/feyn/TChiChipmStauStau_feyn.png||width="150"}}||
||44||<:>'''TChiWH'''<<Anchor(TChiWH)>>||`[[[W]],[[higgs]]]`||{{http://smodels.hephy.at/feyn/TChiWH_feyn.png||width="150"}}||
||45||<:>'''TChiWW'''<<Anchor(TChiWW)>>||`[[[W+]],[[W-]]]`||{{http://smodels.hephy.at/feyn/TChiWW_feyn.png||width="150"}}||
||46||<:>'''TChiWZ'''<<Anchor(TChiWZ)>>||`[[[W]],[[Z]]]`||{{http://smodels.hephy.at/feyn/TChiWZ_feyn.png||width="150"}}||
||47||<:>'''TChiWZoff'''<<Anchor(TChiWZoff)>>||`[[[mu+,mu-]],[[l,nu]]]+`<<BR>>`[[[e+,e-]],[[l,nu]]]`||{{http://smodels.hephy.at/feyn/TChiWZoff_feyn.png||width="150"}}||
||48||<:>'''TChipChimSlepSnu'''<<Anchor(TChipChimSlepSnu)>>||`[[[L-],[nu]],[[nu],[L+]]]+`<<BR>>`[[[L+],[nu]],[[nu],[L-]]]+`<<BR>>`[[[L+],[nu]],[[L-],[nu]]]+`<<BR>>`[[[nu],[L+]],[[nu],[L-]]]`||{{http://smodels.hephy.at/feyn/TChipChimSlepSnu_feyn.png||width="150"}}||
||49||<:>'''TChipChimStauSnu'''<<Anchor(TChipChimStauSnu)>>||`[[[ta-],[nu]],[[nu],[ta+]]]+`<<BR>>`[[[ta+],[nu]],[[nu],[ta-]]]+`<<BR>>`[[[ta+],[nu]],[[ta-],[nu]]]+`<<BR>>`[[[nu],[ta+]],[[nu],[ta-]]]`||{{http://smodels.hephy.at/feyn/TChipChimStauSnu_feyn.png||width="150"}}||
||50||<:>'''TGQ'''<<Anchor(TGQ)>>||`[[[jet]],[[jet,jet]]]`||{{http://smodels.hephy.at/feyn/TGQ_feyn.png||width="150"}}||
||51||<:>'''TGQbbq'''<<Anchor(TGQbbq)>>||`[[[b,b]],[[jet]]]`||{{http://smodels.hephy.at/feyn/TGQbbq_feyn.png||width="150"}}||
||52||<:>'''TGQbtq'''<<Anchor(TGQbtq)>>||`[[[b,t]],[[jet]]]`||{{http://smodels.hephy.at/feyn/TGQbtq_feyn.png||width="150"}}||
||53||<:>'''TGQqtt'''<<Anchor(TGQqtt)>>||`[[[jet]],[[t+,t-]]]`||{{http://smodels.hephy.at/feyn/TGQqtt_feyn.png||width="150"}}||
||54||<:>'''TScharm'''<<Anchor(TScharm)>>||`[[[c]],[[c]]]`||{{http://smodels.hephy.at/feyn/TScharm_feyn.png||width="150"}}||
||55||<:>'''TSlepSlep'''<<Anchor(TSlepSlep)>>||`[[[e+]],[[e-]]]+`<<BR>>`[[[mu+]],[[mu-]]]`||{{http://smodels.hephy.at/feyn/TSlepSlep_feyn.png||width="150"}}||


N.B.: Each "()" group corresponds to a branch
