== SModelS: A tool for interpreting simplified-model results from the LHC ==
Sabine Kraml, Suchita Kulkarni, Ursula Laa, Andre Lessa, Veronika Magerl, Wolfgang Magerl, Doris Proschofsky, Michael Traub, Wolfgang Waltenberger

(LPSC Genoble, HEPHY Vienna and USP São Paulo)
||<style="&quot; &amp; quot;color:#FF3333;font-weight:bold;border:none;  &amp; quot; &quot;">SModelS v1.0 is now available for download: ||




 * For questions and comments, send an e-mail to smodels-users@lists.oeaw.ac.at
 * ''To subscribe for announcements and updates, send an e-mail with the topic SUBSCRIBE to'' smodels-users@lists.oeaw.ac.at
 * A quick user guide can be found here: [[http://arxiv.org/abs/arXiv:1412.xxxx|arXiv:1412.xx]]
 * The SModelS manual can be accessed here: [[http://|INCLUDE MANUAL LINK]]

------
If you use SModelS please cite:

 * '''SModelS: a tool for interpreting simplified-model results from the LHC and its application to supersymmetry''' [[http://arxiv.org/abs/arXiv:1312.4175|arXiv:1312.4175]] [[http://link.springer.com/article/10.1140/epjc/s10052-014-2868-5|EPJC May 2014, 74:2868]]
 * Pythia
 * NLLfast
 * PySLHA

------

=== Introduction ===
SModelS is based on a general procedure to decompose Beyond the Standard Model (BSM) collider signatures presenting a Z,,2,, symmetry into Simplified Model Spectrum (SMS) topologies. Our method provides a way to cast BSM predictions for the LHC in a model independent framework,  which can be directly confronted with the relevant experimental constraints.  Our concrete implementation currently focusses on supersymmetry searches with missing energy, for which a large variety of SMS results from ATLAS and CMS are available. The main ingredients are

 * the decomposition of the BSM spectrum into SMS topologies
 * a database of experimental SMS results
 * the interface between decomposition and results database (to check limits)<<BR>><<BR>> {{attachment:scheme.png|SModelS working scheme|width="740"}}

=== Code releases ===
SModelS-v1.0 is coming soon!!!

=== Original SModelS paper ===
An overview of which SMS results were used in this publication is given on the ListOfAnalyses page.

=== Publications using SModelS ===
See the SmodelsPublications

 * '''SModelS: a tool for interpreting simplified-model results from the LHC and its application to supersymmetry''' [[http://arxiv.org/abs/arXiv:1312.4175|arXiv:1312.4175]] [[http://link.springer.com/article/10.1140/epjc/s10052-014-2868-5|EPJC May 2014, 74:2868]]

Sabine Kraml^1^, Suchita Kulkarni^1^, Ursula Laa^2^, Andre Lessa^3^,  Wolfgang Magerl^2^, Doris Proschofsky^2^, Wolfgang Waltenberger^2^ ^1^LPSC Genoble    ^2^HEPHY Vienna   ^3^USP São Paulo

 * '''LHC constraints on light neutralino dark matter in the MSSM''' <<BR>>  by Genevieve Belanger, Guillaume Drieu La Rochelle, Beranger Dumont, Rohini M. Godbole, Sabine Kraml, Suchita Kulkarni, [[http://arxiv.org/abs/arXiv:1308.3735|arXiv:1308.3735]]

=== Talks on SModelS ===
See the SmodelsTalks page

=== SModelS online ===
||<style="&quot; &amp; quot;  &amp; amp;  quot;color:#FF3333;font-weight:bold;border:none;   &amp; amp;  quot;  &amp; quot; &quot;">You can try out SModelS online ||


Currently there are two options available:

 * the generic [[http://smodels.hephy.at/online/slha.py|SLHA web interface]] to SModelS, where you can upload a SUSY spectrum in SLHA format (we recommend that input file contains the decay branching ratios as well) and

 * the [[http://smodels.hephy.at/online/pmssm.py|pMSSM web interface]], where you can input MSSM soft terms at the weak scale, and the spectrum will be calculated using [[https://spheno.hepforge.org/|SPheno 3.2.3]] before being run through SModelS.

SModelS online uses [[http://pythia6.hepforge.org/|Pythia 6.4.27]], [[http://web.physik.rwth-aachen.de/service/wiki/bin/view/Kraemer/SquarksandGluinos|nllfast 1.2, 2.1, 3.0, 4.01dcpl, 5.01dcpl]], [[http://root.cern.ch|Root 5.34/09]], and [[http://www.insectnation.org/projects/pyslha|pyslha 3.0.0]] (in addition to SPheno).  Please cite also these backend codes if you use the SModelS online interface for your studies.

Finally, let us know about any comments or suggestions.  Have fun!

=== SMS wishlist ===
A wishlist regarding the presentation of SMS results was worked out at the 2013 Les Houches workshop, see [[http://phystev.in2p3.fr/wiki/2013:groups:np:susysms|this page]].

=== For developers (internal) ===
Developers please visit the DevelopersPage.
||<20%  style="&quot; &amp; quot;  &amp; amp;  quot;   &amp; amp;  amp;   quot;    &amp; amp;  amp;   amp;    quot;     &amp; amp;  amp;   amp;    amp;     quot;border:none;                               ;text-align:center&amp; amp;  amp;   amp;    amp;     quot;      &amp; amp;  amp;   amp;    quot;     &amp; amp;  amp;   quot;    &amp; amp;  quot;   &amp; quot;  &quot; "> {{http://micheldesvignes38.free.fr/ITSarchitep/logos/logoLPSC.jpg||width="180pt"}} ||
||<10%  style="&quot; &amp; quot;  &amp; amp;  quot;   &amp; amp;  amp;   quot;    &amp; amp;  amp;   amp;    quot;     &amp; amp;  amp;   amp;    amp;     quot;border:none;                               ;text-align:center&amp; amp;  amp;   amp;    amp;     quot;      &amp; amp;  amp;   amp;    quot;     &amp; amp;  amp;   quot;    &amp; amp;  quot;   &amp; quot;  &quot; "> {{http://www.hephy.at/fileadmin/img/logo_hephy.png||width="300pt"}} ||
||<60%  style="&quot; &amp; quot;  &amp; amp;  quot;   &amp; amp;  amp;   quot;    &amp; amp;  amp;   amp;    quot;     &amp; amp;  amp;   amp;    amp;     quot;border:none;                               ;text-align:center&amp; amp;  amp;   amp;    amp;     quot;      &amp; amp;  amp;   amp;    quot;     &amp; amp;  amp;   quot;    &amp; amp;  quot;   &amp; quot;  &quot; "> {{http://smodels.hephy.at/images/usp.gif}} ||


