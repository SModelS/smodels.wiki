= Database ToDo List =

  * Validate Fastlim (available txnames) (AL)
  * Check validation plots (both EM and UL) (AL)
  * Build validation plots for EM with best SR, temperature for efficiencies and  produce comparison of  (SR upper limit)/efficiency   versus official UL  (AL) [Andre will do at the time of validating fastlim]
  * Cross-check the database (UL) [Long term]
  * Add homegrown EM (CheckMATE and MA5) (UL,FA) [TSlepSlep from ATLAS-SUSY-2013-11, done and validated, TChiWZ on the way: SuK]
  * Clean database for release

== Done ==

  * Include ATLAS and CMS 13 TeV (showcases) (FA,UL) [Done with implementation and validation of ATLAS UL 13 TeV, CMS UL 13 TeV implemented but not validated]
  * Truncate numbers in EMs and UL values (WW)
  * HepDATA versioning (SK,WW) 
    * HepDATA versioning is coded in the URL, unfortunately, the URLs for existing analyses change if we want to take versioning into account. There is no obvious way to turn an existing URL into version compatible HepDATA URL. May be we can ask F. Krauss to guide us about whether there is a systematic way to change our existing URLs to the new ones? [SuK]
     SK: no need to modify 8 TeV database, just use new HEPData format from now on (for 13 teV results)
  * Add 1 sigma bands (when available) to validation plots (WW)
