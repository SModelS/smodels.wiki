#acl +DeveloperGroup:read,write,revert -All:write +All:read Default 

= SMS dictionary =
This page intends to collect information about how we map the SModelS description of 
events onto the Tx nomenclature. It has been created with the [[http://smodels.hephy.at/gitweb/?p=smodels-tools.git;a=blob;f=bin/smsDictionary.py;h=25451211ccf1d38e98c34b9d42e44deb39c6d6ea;hb=refs/heads/develop|smsDictionary.py]] tool. 

The list has been created from the database version August2014 (afs/Jan2014-based).

There is also a ListOfAnalyses.

The dictionary is split up by production:  [[#none|not categorized]], [[#colored|colored production]], [[#third|third generation]]

== colored production ==
<<Anchor(colored)>>
||<#EEEEEE:> '''#''' ||<#EEEEEE:> '''Tx''' ||<#EEEEEE:> '''Topology''' ||<#EEEEEE:> '''Graph''' ||<#EEEEEE:> '''Results''' ||
||1||<:>'''T1'''<<Anchor(T1)>>||vertices: (2)(2) <<BR>>  insertions: (2,0)(2,0) <<BR>> `[[[jet,jet]],[[jet,jet]]]`||{{http://smodels.hephy.at/feyn/T1_feyn.png||width="150"}}|| ||
||2||<:>'''T2'''<<Anchor(T2)>>||vertices: (2)(2) <<BR>>  insertions: (1,0)(1,0) <<BR>> `[[[jet]],[[jet]]]`||{{http://smodels.hephy.at/feyn/T2_feyn.png||width="150"}}|| ||
||3||<:>'''T5WW'''<<Anchor(T5WW)>>||vertices: (3)(3) <<BR>>  insertions: (2,1,0)(2,1,0) <<BR>> `[[[jet,jet],[W]],[[jet,jet],[W]]]`||{{http://smodels.hephy.at/feyn/T5WW_feyn.png||width="150"}}|| ||
||4||<:>'''T1bbbb'''<<Anchor(T1bbbb)>>||vertices: (2)(2) <<BR>>  insertions: (2,0)(2,0) <<BR>> `[[[b,b]],[[b,b]]]`||{{http://smodels.hephy.at/feyn/T1bbbb_feyn.png||width="150"}}|| ||
||5||<:>'''T1tttt'''<<Anchor(T1tttt)>>||vertices: (2)(2) <<BR>>  insertions: (2,0)(2,0) <<BR>> `[[[t,t]],[[t,t]]]`||{{http://smodels.hephy.at/feyn/T1tttt_feyn.png||width="150"}}|| ||
||6||<:>'''T5tttt'''<<Anchor(T5tttt)>>||vertices: (3)(3) <<BR>>  insertions: (1,1,0)(1,1,0) <<BR>> `[[[t],[t]],[[t],[t]]]`||{{http://smodels.hephy.at/feyn/T5tttt_feyn.png||width="150"}}|| ||

== third generation ==
<<Anchor(third)>>
||<#EEEEEE:> '''#''' ||<#EEEEEE:> '''Tx''' ||<#EEEEEE:> '''Topology''' ||<#EEEEEE:> '''Graph''' ||<#EEEEEE:> '''Results''' ||
||7||<:>'''T2bb'''<<Anchor(T2bb)>>||vertices: (2)(2) <<BR>>  insertions: (1,0)(1,0) <<BR>> `[[[b]],[[b]]]`||{{http://smodels.hephy.at/feyn/T2bb_feyn.png||width="150"}}|| ||
||8||<:>'''T2tt'''<<Anchor(T2tt)>>||vertices: (2)(2) <<BR>>  insertions: (1,0)(1,0) <<BR>> `[[[t]],[[t]]]`||{{http://smodels.hephy.at/feyn/T2tt_feyn.png||width="150"}}|| ||
||9||<:>'''T6bbWW'''<<Anchor(T6bbWW)>>||vertices: (3)(3) <<BR>>  insertions: (1,1,0)(1,1,0) <<BR>> `[[[b],[W]],[[b],[W]]]`||{{http://smodels.hephy.at/feyn/T6bbWW_feyn.png||width="150"}}|| ||
||10||<:>'''T6ttWW'''<<Anchor(T6ttWW)>>||vertices: (3)(3) <<BR>>  insertions: (1,1,0)(1,1,0) <<BR>> `[[[t+],[W-]],[[t+],[W-]]]+[[[t-],[W+]],[[t-],[W+]]]+[[[t+],[W-]],[[t-],[W+]]]`||{{http://smodels.hephy.at/feyn/T6ttWW_feyn.png||width="150"}}|| ||
||11||<:>'''T6bbWWon'''<<Anchor(T6bbWWon)>>||vertices: (3)(3) <<BR>>  insertions: (1,1,0)(1,1,0) <<BR>> `[[[b],[W]],[[b],[W]]]`||{{http://smodels.hephy.at/feyn/T6bbWWon_feyn.png||width="150"}}|| ||
||12||<:>'''T6bbWWoff'''<<Anchor(T6bbWWoff)>>||vertices: (3)(3) <<BR>>  insertions: (1,2,0)(1,2,0) <<BR>> `[[[b],[L,nu]],[[b],[L,nu]]] + [[[b],[L,nu]],[[b],[jet,jet]]] + [[[b],[jet,jet]],[[b],[jet,jet]]]`||{{http://smodels.hephy.at/feyn/T6bbWWoff_feyn.png||width="150"}}|| ||

== not categorized ==
<<Anchor(none)>>
||<#EEEEEE:> '''#''' ||<#EEEEEE:> '''Tx''' ||<#EEEEEE:> '''Topology''' ||<#EEEEEE:> '''Graph''' ||<#EEEEEE:> '''Results''' ||
||13||<:>'''T2_!OneSq'''<<Anchor(T2_OneSq)>>||vertices: (2)(2) <<BR>>  insertions: (1,0)(1,0) <<BR>> `[[[jet]],[[jet]]]`||{{http://smodels.hephy.at/feyn/T2_OneSq_feyn.png||width="150"}}|| ||


Obs: Each "()" group corresponds to a branch
