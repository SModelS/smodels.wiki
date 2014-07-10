#acl +Known:read,write,revert -All:write,read Default
== People: ==
||SuK - [[SuchitaKulkarni|Suchita]] ||UL - [[UrsulaLaa|Ursula]] ||WM [[WolfgangMagerl|Wolfi M]] || AL - [[Andre Lessa|Andre]] ||
||WW - [[walten|Wolfgang W]] ||SK - [[SabineKraml|Sabine]] ||VM - [[VeronikaMagerl|Vron, Michi, Alex]] || ||


== Fixes to be done for 1.0 ==
 * migrate IO and SLHA checker to develop branch. Check the code. [UL,SuK,WW,LA]
 * introduce an upper bound to the computation time of pythia6 [WM, WW]
 * Check back with the experimentalists about ATLAS-SUSY-2013-11 hepdata data [UL,SuK,SK] 
   http://hepdata.cedar.ac.uk/view/ins1286761/all;jsessionid=1jrs59e11cjse
 * clean up database, check it all [VM]

== Validation to be done for 1.0 ==
 * add and check new results [VM, UL, SuK]
 * validate new results [VM] AL will give VM the current implementation.

== Presentation issues to be done for 1.0 ==
 * FAQ and recipes [AL, SuK, UL, WW]: please write ipython notebooks, see smodels/recipes. I (WW) will transform them to html pages.
 * Write the manual [WM starts]
 * Installation / deployment [WW, WM]
 * Update wiki pages [WW]

== Tasks for later ==
 * Introduce pythia8 [VM]
 * Introduce !MicroMegas as an external tool [VM, WW]
 * turn xsecComputer into a class [WW]
 * Make the experiments folder object oriented [VM, WW, WM]
 * rethink mass compression
 

== Tasks for much later ==
 * Introduce efficiency maps [AL, UL, VM]
 * Define an SLHA standard for simplified models results [Les Houches]
 * implement HCSP and educate the rest of the smodels group about it [AL]


== Done ==
 * Turn SmsDictionary into a script [WW]
 * Turn ListOfAnalyses into a script [WW, VM]
 * make sure the smodels directory can be renamed [WW]
 * make it possible to compute LO xsecs with !MicroMegas, but compute the higher order cross sections
   with SModelS [UL, AL]
 * Fix testSlhaChecks.py, currently the bad file test reports an error. [UL]
 * validate refactored version [SuK, AL, UL]
 * List known issues with pythia6 [WW] See [[ KnownIssuesWithExternalTools ]]
 * Remove dependency on pretty tables [WM,WW]
