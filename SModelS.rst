#acl Known:read,write,revert All:read
||<style="&quot;border:none; &quot;"> ||<99%  style="&quot;text-align:center;border:none; &quot;"> {{http://smodels.hephy.at/images/banner.png}} ||


== SModelS: A tool for interpreting simplified-model results from the LHC ==
Sabine Kraml^1^, Suchita Kulkarni^1^, Ursula Laa^2^, Andre Lessa^3^,  Wolfgang Magerl^2^, Doris Proschofsky^2^, Wolfgang Waltenberger^2^

^1^LPSC Genoble    ^2^HEPHY Vienna   ^3^USP São Paulo

[[http://link.springer.com/article/10.1140/epjc/s10052-014-2868-5|EPJC May 2014, 74:2868]]


<<TableOfContents>>

=== Introduction ===
SModelS is based on a general procedure to decompose Beyond the Standard Model (BSM) collider signatures presenting a Z,,2,, symmetry into Simplified Model Spectrum (SMS) topologies. Our method provides a way to cast BSM predictions for the LHC in a model independent framework,  which can be directly confronted with the relevant experimental constraints.  Our concrete implementation currently focusses on supersymmetry searches with missing energy, for which a large variety of SMS results from ATLAS and CMS are available. The main ingredients are

 * the decomposition of the BSM spectrum into SMS topologies
 * a database of experimental SMS results
 * the interface between decomposition and results database (to check limits)<<BR>><<BR>> {{attachment:scheme.png|SModelS working scheme|width="740"}}

=== SModelS Publication ===
 * '''SModelS: a tool for interpreting simplified-model results from the LHC and its application to supersymmetry''', the SModelS team,   [[http://link.springer.com/article/10.1140/epjc/s10052-014-2868-5|EPJC May 2014, 74:2868]]


=== SModelS online ===
||<style="&quot;color:#FF3333;font-weight:bold;border:none; &quot;">You can try out SModelS online ||

Currently there are two options available:

 * the generic [[http://smodels.hephy.at/online/slha.py|SLHA web interface]] to SModelS, where you can upload a SUSY spectrum in SLHA format (we recommend that input file contains the decay branching ratios as well) and 

 * the [[http://smodels.hephy.at/online/pmssm.py|pMSSM web interface]], where you can input MSSM soft terms at the weak scale, and the spectrum will be calculated using [[https://spheno.hepforge.org/|SPheno 3.2.3]] before being run through SModelS.

SModelS online uses [[http://pythia6.hepforge.org/|Pythia 6.4.27]], [[http://web.physik.rwth-aachen.de/service/wiki/bin/view/Kraemer/SquarksandGluinos|nllfast 1.2, 2.1, 3.0, 4.01dcpl, 5.01dcpl]], [[http://root.cern.ch|Root 5.34/09]], and [[http://www.insectnation.org/projects/pyslha|pyslha 3.0.0]] (in addition to SPheno). 
Please cite also these backend codes if you use the SModelS online interface for your studies.  

Finally, let us know about any comments or suggestions.  Have fun!

=== Documentation ===

All of SModelS' documentation is available online:

 * The user manual: http://smodels.hephy.at/manual/

 * The documentation of the API: http://smodels.hephy.at/documentation/
 
 * Learning-by-doing: A list of SModelS recipes -- http://smodels.hephy.at/online/recipes.py

=== Mailing List ===
To receive future announcements about SModelS (such as public release, updates, new studies, etc), you can subscribe to the [[https://lists.oeaw.ac.at/mailman/listinfo/smodels-info|SModelS-info mailing list]]

=== Currently implemented SMS results ===
An overview of which SMS results are currently available in the database is given on the ListOfAnalyses page.

=== Publications using SModelS ===
 * '''LHC constraints on light neutralino dark matter in the MSSM''' <<BR>>  by Genevieve Belanger, Guillaume Drieu La Rochelle, Beranger Dumont, Rohini M. Godbole, Sabine Kraml, Suchita Kulkarni, [[http://arxiv.org/abs/arXiv:1308.3735|arXiv:1308.3735]]

=== Talks on SModelS ===
 * ''Limits and Fits from Simplified Models''<<BR>> Jory Sonneveld, at [[http://www.nikhef.nl/pub/theory/center.html|Nikhef Theory Center Meeting]] in Amsterdam, 24 October 2014 [[http://phys.onmybike.nl/sonneveld_nikhef.pdf|slides]]
 * ''SModels: A Tool for Making Systematic Use of Simplified Models''<<BR>> Andre Lessa, at [[http://www.ictp-saifr.org/?page_id=5313|GOAL Workshop]] in Sao Paulo, 15 August 2014
 * ''Making the most the SMS results''<<BR>>Suchita Kulkarni, at [[http://indico.fuw.edu.pl/contributionDisplay.py?sessionId=53&contribId=235&confId=0|PASCOS]] in Warsaw, 26 June 2014.
 * ''From experimental LHC data to the Next Standard Model -- the simplified models approach''<<BR>>Wolfgang Waltenberger at the TU Wien theory seminar 12 june 2014 [[http://www.hephy.at/user/walten/grumi_seminar.pdf|slides]]
 * ''SModelS - Interpreting Simplified Models Results''<<BR>>Ursula Laa at GDR terascale 03 June 2014 [[https://indico.in2p3.fr/getFile.py/access?contribId=10&sessionId=4&resId=0&materialId=slides&confId=8565|slides]]
 * ''Introducing SModelS - a tool for testing LHC results using simplified  models''<<BR>>Suchita Kulkarni at PASCOS-2013, Taipei 20 Nov 2013 [[attachment:Kulkarni_PASCOS.pdf]]
 * ''Progress Report from SModelS and Aachen''<<BR>>Suchita Kulkarni at the CERN, co-ordinating simplified models effort 29 Oct 2013 [[attachment:Kulkarni_CERN.pdf]]
 * ''Introducing SModelS''<<BR>>Suchita Kulkarni at the GDR terascale 29 Oct 2013 [[attachment:Kulkarni_Annecy.pdf]]
 * ''Introducing SModelS with an application to light neutralino''<<BR>>Suchita Kulkarni at the Dark Side of the Universe meeting 15 Oct 2013 [[attachment:Kulkarni_DSU.pdf]]
 * ''Making systematic use of the experimental simplified model results.''<<BR>>Wolfgang Waltenberger in the CMS SUSY group, 1 Oct 2013 [[attachment:susypag.pdf]]
 * ''Application of ATLAS and CMS simplified models results to theories beyond the Standard Model''<<BR>>Ursula Laa at the [[http://www.oepg.at/index.php?item=156&lang=en|OePG / SPS annual meeting]] in Linz, 4 Sep 2013  [[attachment:uschi_oepg2013.pdf]]
 * ''Making systematic use of the experimental simplified model results.'' <<BR>> Andre Lessa (for W Waltenberger) at [[http://susy2013.ictp.it|SUSY13]], 26-31 Aug 2013, Trieste [[http://susy2013.ictp.it/lecturenotes/01_Monday/SUSY_Phenomenology/Lessa.pdf|slides]]
 * ''A generic SMS decomposition of SUSY spectra.'' <<BR>> Suchita Kulkarni at the Helmholtz Allianz [[https://indico.desy.de/conferenceDisplay.py?confId=7204|SUSY Workshop]], 6-8 May 2013, DESY [[https://indico.desy.de/getFile.py/access?contribId=27&sessionId=3&resId=0&materialId=slides&confId=7204|slides]]

=== SMS wishlist ===
A wishlist regarding the presentation of SMS results was worked out at the 2013 Les Houches workshop, see [[http://phystev.in2p3.fr/wiki/2013:groups:np:susysms|this page]].

=== For developers (internal) ===
Developers please visit the DevelopersPage.
||<20%  style="&quot; &amp; quot;  &amp; amp;  quot;   &amp; amp;  amp;   quot;border:none;                             ;text-align:center&amp; amp;  amp;   quot;    &amp; amp;  quot;   &amp; quot;  &quot; "> {{http://micheldesvignes38.free.fr/ITSarchitep/logos/logoLPSC.jpg||width="180pt"}} ||
||<10%  style="&quot; &amp; quot;  &amp; amp;  quot;   &amp; amp;  amp;   quot;border:none;                             ;text-align:center&amp; amp;  amp;   quot;    &amp; amp;  quot;   &amp; quot;  &quot; "> {{http://www.hephy.at/fileadmin/img/logo_hephy.png||width="300pt"}} ||
||<60%  style="&quot; &amp; quot;  &amp; amp;  quot;   &amp; amp;  amp;   quot;border:none;                             ;text-align:center&amp; amp;  amp;   quot;    &amp; amp;  quot;   &amp; quot;  &quot; "> {{http://smodels.hephy.at/images/usp.gif}} ||
