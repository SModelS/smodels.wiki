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

=== Code releases ===
SModelS-v1.0


=== Publications using SModelS ===
See the SmodelsPublications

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
