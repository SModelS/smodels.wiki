#acl Known:read,write,revert All:read
||<style="&quot; &amp; quot;  &amp; amp;  quot;border:none;   &amp; amp;  quot;  &amp; quot; &quot;"> ||<99%  style="&quot; &amp; quot;  &amp; amp;  quot;border:none;                            ;text-align:center&amp; amp;  quot;   &amp; quot;  &quot; "> {{http://smodels.hephy.at/images/smodels.gif}} ||


== SModelS: A tool for interpreting simplified-model results from the LHC ==
Sabine Kraml^1^, Suchita Kulkarni^1^, Ursula Laa^2^, Andre Lessa^3^,  Wolfgang Magerl^2^, Doris Proschofsky^2^, Wolfgang Waltenberger^2^

^1^LPSC Genoble    ^2^HEPHY Vienna   ^3^USP São Paulo

[[http://arxiv.org/abs/arXiv:1312.4175|arXiv:1312.4175]]

<<TableOfContents>>

=== Mailing List ===
''To receive future announcements about SModelS (such as the public release), you can subscribe to''

[[https://lists.oeaw.ac.at/mailman/listinfo/smodels-info|SModelS-info mailing list]]

=== Introduction ===
SModelS is based on a general procedure to decompose Beyond the Standard Model (BSM) collider signatures presenting a Z,,2,, symmetry into Simplified Model Spectrum (SMS) topologies. Our method provides a way to cast BSM predictions for the LHC in a model independent framework,  which can be directly confronted with the relevant experimental constraints.  Our concrete implementation currently focusses on supersymmetry searches with missing energy, for which a large variety of SMS results from ATLAS and CMS are available. The main ingredients are

 * the decomposition of the BSM spectrum into SMS topologies
 * a database of experimental SMS results
 * the interface between decomposition and results database (to check limits)<<BR>><<BR>> {{attachment:scheme.png|SModelS working scheme|width="740"}}

=== SModelS Publication ===
 * '''SModelS: a tool for interpreting simplified-model results from the LHC and its application to supersymmetry''', the SModelS team,   [[http://arxiv.org/abs/arXiv:1312.4175|arXiv:1312.4175]]

=== Talks on SModelS ===
 * ''Introducing SModelS - a tool for testing LHC results using simplified  models''<<BR>>Suchita Kulkarni at PASCOS-2013, Taipei 20 Nov 2013 [[attachment:Kulkarni_PASCOS.pdf]]
 * ''Progress Report from SModelS and Aachen''<<BR>>Suchita Kulkarni at the CERN, co-ordinating simplified models effort 29 Oct 2013 [[attachment:Kulkarni_CERN.pdf]]
 * ''Introducing SModelS''<<BR>>Suchita Kulkarni at the GDR terascale 29 Oct 2013 [[attachment:Kulkarni_Annecy.pdf]]
 * ''Introducing SModelS with an application to light neutralino''<<BR>>Suchita Kulkarni at the Dark Side of the Universe meeting 15 Oct 2013 [[attachment:Kulkarni_DSU.pdf]]
 * ''Making systematic use of the experimental simplified model results.''<<BR>>Wolfgang Waltenberger in the CMS SUSY group, 1 Oct 2013 [[attachment:susypag.pdf]]
 * ''Application of ATLAS and CMS simplified models results to theories beyond the Standard Model''<<BR>>Ursula Laa at the [[http://www.oepg.at/index.php?item=156&lang=en|OePG / SPS annual meeting]] in Linz, 4 Sep 2013  [[attachment:uschi_oepg2013.pdf]]
 * ''Making systematic use of the experimental simplified model results.'' <<BR>> Andre Lessa (for W Waltenberger) at [[http://susy2013.ictp.it|SUSY13]], 26-31 Aug 2013, Trieste [[http://susy2013.ictp.it/lecturenotes/01_Monday/SUSY_Phenomenology/Lessa.pdf|slides]]
 * ''A generic SMS decomposition of SUSY spectra.'' <<BR>> Suchita Kulkarni at the Helmholtz Allianz [[https://indico.desy.de/conferenceDisplay.py?confId=7204|SUSY Workshop]], 6-8 May 2013, DESY [[https://indico.desy.de/getFile.py/access?contribId=27&sessionId=3&resId=0&materialId=slides&confId=7204|slides]]

=== Publications using SModelS ===
 * '''LHC constraints on light neutralino dark matter in the MSSM''' <<BR>>  by Genevieve Belanger, Guillaume Drieu La Rochelle, Beranger Dumont, Rohini M. Godbole, Sabine Kraml, Suchita Kulkarni, [[http://arxiv.org/abs/arXiv:1308.3735|arXiv:1308.3735]]

=== Currently implemented SMS results ===
An overview of which SMS results are currently available in the database is given on the ListOfAnalyses page.

=== SModelS online === (Currently in maintenance until Monday, please come back later to try this)
||<style="color: #FF3333; font-weight: bold; border: none;"> You can try out SModelS online: ||

 * If you wish to input soft parameters for a pMSSM point, use the [[http://smodels.hephy.at/pmssm-cgi/pmssm.py|pmssm web interface]] of SModelS. The spectrum will be calculated using [[https://spheno.hepforge.org/ | SPheno - 3.2.3 ]] and the branching ratios will be computed using [[http://www.itp.kit.edu/~maggie/SUSY-HIT/ | SUSYHIT - 1.2]]. 
 * Here is a more generic [[http://smodels.hephy.at/pmssm-cgi/slha.py|SLHA web interface]] to SModelS. Please make sure that the input file contains branching ratios as well. In this case, no input parameters are recomputed, all the parameters are used directly from the input file.

SModelS online uses: [[ http://pythia6.hepforge.org/ | pythia 6.4.27]], [[http://web.physik.rwth-aachen.de/service/wiki/bin/view/Kraemer/SquarksandGluinos | nllfast 1.2 and 2.1]], [[http://root.cern.ch|root 5.34/09]], and [[http://www.insectnation.org/projects/pyslha| pyslha 2.1.2]] in addition to the above programs 

Please cite the relevant backend codes as well, if you decide to use this SModelS online interface for your studies. Let us know about any comments or suggestions you have. 
Have fun!

=== SMS wishlist ===
A wishlist regarding the presentation of SMS results was worked out at the 2013 Les Houches workshop, see [[http://phystev.in2p3.fr/wiki/2013:groups:np:susysms|this page]].

=== For developers (internal) ===
Developers please visit the DevelopersPage.
||<20%  style="&quot; &amp; quot;  &amp; amp;  quot;border:none;                            ;text-align:center&amp; amp;  quot;   &amp; quot;  &quot; "> {{http://micheldesvignes38.free.fr/ITSarchitep/logos/logoLPSC.jpg||width="180pt"}} ||
||<10%  style="&quot; &amp; quot;  &amp; amp;  quot;border:none;                            ;text-align:center&amp; amp;  quot;   &amp; quot;  &quot; "> {{http://www.hephy.at/fileadmin/img/logo_hephy.png||width="300pt"}} ||
||<60%  style="&quot; &amp; quot;  &amp; amp;  quot;border:none;                            ;text-align:center&amp; amp;  quot;   &amp; quot;  &quot; "> {{http://smodels.hephy.at/images/usp.gif}} ||
