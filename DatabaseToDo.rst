#acl +DeveloperGroup:read,write,revert -All:write,read Default
<<LockedPage()>>

= Database ToDo List =

Other todo lists: CodeToDo, DocsToDo, PhysicsToDo
== TODO for v1.1 ==

== TODO for v1.1.1 ==
  * add CMS-PAS-13-008 (FA)
  * home-grown TGQ maps for different gluino and squark masses would be extremely useful, see also PhysicsToDo

== Long term ==
  * Harmonize how comments are treated
  * Discuss possibility of giving our validations to CheckMATE people to publish on their website/ to link our page 


== Done ==
  * Freeze database (WW, waiting for bibtex, SuKu bibtex is done)
  * Check superseded flags (Federico)
  * Talk with WA about the observed->expected UL maps (WW)
  * Clean up tarball (WW)
  * Check validation plots (both EM and UL) (AL, SuK)
  * Fix factors, condition, constraints in the convertion code for FastLim Em analyses [WW]
  * Add homegrown EM (CheckMATE and MA5) (UL,FA) [TSlepSlep from ATLAS-SUSY-2013-11, done and validated, TChiWZ on the way: SuK]
  * Cross-check the database (UL) [Long term]
  * Build validation plots for EM with best SR, temperature for efficiencies and  produce comparison of  (SR upper limit)/efficiency   versus official UL  (AL) [Andre will do at the time of validating fastlim]
  * Validate Fastlim (available txnames) (AL)
  * Include ATLAS and CMS 13 TeV (showcases) (FA,UL) 
  * Truncate numbers in EMs and UL values (WW)
  * HepDATA versioning (SK,WW) 
    * HepDATA versioning is coded in the URL, unfortunately, the URLs for existing analyses change if we want to take versioning into account. There is no obvious way to turn an existing URL into version compatible HepDATA URL. May be we can ask F. Krauss to guide us about whether there is a systematic way to change our existing URLs to the new ones? [SuK]
     SK: no need to modify 8 TeV database, just use new HEPData format from now on (for 13 teV results)
  * Add 1 sigma bands (when available) to validation plots (WW)
  *correct "superseded by" field so it is set only when the results that supersedes is actually available in the DB [FA]
  * CMS-SUS-13-015 is a PAS and not a pub analysis -> to be fixed DONE [FA]
  * move other "superseded by" cases to comment field [FA]
  * Fix CMS-SUS-13-021 EM buggy in EM names' [FA] ??? I guess it was 14021 since 13021 is not in the database


== List of EM produced by Federico ==
  * ATLAS-SUSY-2013-11 : TSlepSlep, TChiWW, TChiWWoff [MA5]
  * ATLAS-SUSY-2013-05 : T2bb [CM]
  * ATLAS-SUSY-2013-04 : T5WW, T5WWoff, T5ZZ, T5ZZoff, T2tt, T2ttoff, T1bbbb, T1btbt [MA5]
  * CMS-SUS-13-012     : T5WW, T5WWoff, T5ZZ, T5ZZoff, TChiWZ, TChiWZoff, TChiWW, TChiWWoff, TChiZZ, TChiZZoff, T2bb, T2tt, T2ttoff, T1bbbb, T1btbt [MA5]
