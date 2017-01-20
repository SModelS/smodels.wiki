## page was renamed from ListOfAnalyses
#acl +DeveloperGroup:read,write,revert -All:write,read Default
<<LockedPage()>>

||<style="&quot;border:none; &quot;"> ||<100%  style="&quot;text-align:center;border:none; &quot; "> {{http://smodels.hephy.at/images/banner.png}} ||


== SModelS: A tool for interpreting simplified-model results from the LHC ==
Federico Ambrogi, Sabine Kraml, Suchita Kulkarni, Ursula Laa, Andre Lessa, Veronika Magerl, Jory Sonneveld, Michael Traub, Wolfgang Waltenberger

------
||<style="&quot;color:#FF3333;font-weight:bold;border:none; &quot;">Mon Jan 23 2017: SModelS v1.1.0 is now available for download: ||<style="&quot;border:none; &quot;">[[http://smodels.hephy.at/cgi-bin/download.py?version=1.1.0|smodels-v1.1.0.tgz]] ||

 * Additional tarball containing fastlim results smodels-v1.1-fastlim-1.0.tgz
 * Release notes are available [[http://smodels.hephy.at/downloads/ReleaseNotes11|here]].
 * A more detailed documentation is available in the  [[http://smodels.hephy.at/docs/v1.1.0/manual/build/html/|online Manual v1.1.0]]
 * Known problems are listed [[#knownissues|here]]
 * For questions and comments, send an e-mail to smodels-users@lists.oeaw.ac.at
 * ''To subscribe for announcements and updates, send an e-mail with the topic SUBSCRIBE to'' smodels-users@lists.oeaw.ac.at

'''If you use SModelS-v1.1.0, please cite''' the SModelS v1.1 user manual (arXiv:1701.YYYY), the quick guide (arXiv:1412.1745), the original SModelS paper (arXiv:1312.4175) as well as the tools used by the code: Pythia6.4, NLL-fast and PySLHA. For convenience a .bib file is provided with the code containing all relevant references. Likewise, a .bib file is provided in the database folder with references to all the ATLAS and CMS analyses used.

------
=== Introduction ===
SModelS is based on a general procedure to decompose Beyond the Standard Model (BSM) collider signatures presenting a Z,,2,, symmetry into Simplified Model Spectrum (SMS) topologies. Our method provides a way to cast BSM predictions for the LHC in a model independent framework,  which can be directly confronted with the relevant experimental constraints.  Our concrete implementation currently focusses on supersymmetry searches with missing energy, for which a large variety of SMS results from ATLAS and CMS are available. The main ingredients are

 * the decomposition of the BSM spectrum into SMS topologies
 * a database of experimental SMS results
 * the interface between decomposition and results database (to check limits)<<BR>><<BR>> {{http://smodels.hephy.at/smodelsweb/scheme.png|SModelS working scheme|width="680"}}

=== SModelS-v1.1.1 reference ===
 * '''SModelS v1.1 user manual''' <<BR>> Federico Ambrogi, Sabine Kraml, Suchita Kulkarni, Ursula Laa, Andre Lessa, Veronika Magerl, Jory Sonneveld, Michael Traub, Wolfgang Waltenberger, [[http://arxiv.org/abs/arXiv:1701.YYYY|arXiv:1701.YYYY]]

=== Original SModelS paper ===
 * '''SModelS: a tool for interpreting simplified-model results from the LHC and its application to supersymmetry''' <<BR>> Sabine Kraml, Suchita Kulkarni, Ursula Laa, Andre Lessa,  Wolfgang Magerl, Doris Proschofsky, Wolfgang Waltenberger,[[http://arxiv.org/abs/arXiv:1312.4175|arXiv:1312.4175]][[http://link.springer.com/article/10.1140/epjc/s10052-014-2868-5|EPJC May 2014, 74:2868]]

=== SMS dictionary ===
An SMS dictionary explaining the Tx names is given [[http://smodels.hephy.at/wiki/SmsDictionary|here]]

=== List Of Analyses ===
  * A list of analyses contained in SModelS-v1.1.0 database is [[http://smodels.hephy.at/wiki/ListOfAnalysesv11|here]]
  * A list of analyses including superseded results is [[http://smodels.hephy.at/wiki/ListOfAnalysesWithSuperseded|here]]
  * The validation results for all analyses are available [[http://smodels.hephy.at/wiki/Validationv11|here]]

------
<<Anchor(knownissues)>>
=== Known issues ===
 * v1.1:
   * Memory consumption can be quite high, especially in multi-core mode. (There is no memory sharing between the processes). We intend to improve this in v1.2.

   * If the database is rebuilt (e.g. because the content of the text database has been changed), the interpolations of the upper limits can vary by tiny amounts depending on a machine's specific CPU. As a consequence, the final results may differ slightly. We intend to make the code fully machine-independent in v1.2.

 * Previous versions:
   * The [[http://smodels.hephy.at/downloads/database.bib | database.bib ]]  file is missing in v1.0.2 and v1.0.3.
   * In version <= v1.0.3: Temporary directories created while using the cross section computer (via script runTools.py) are not removed from the memory. They are empty as the contents are automatically deleted. Manually cleaning temporary directories is advised especially when running on a large number of points.


=== Code releases ===
For previous code releases, see [[PreviousCodeReleases|Download]].

=== Database updates ===
None right now, current release ({{{v1.1.0}}}) is included in the latest version.
See the release notes [[http://smodels.hephy.at/downloads/ReleaseNotes11|here]].

=== Publications and Talks ===
See the [[SmodelsTalks|publications and talks]] page

=== SMS wishlist ===
A wishlist regarding the presentation of SMS results was worked out at the 2013 Les Houches workshop, see [[http://phystev.in2p3.fr/wiki/2013:groups:np:susysms|this page]].

=== For developers (internal) ===
Developers please visit the DevelopersPage.
||<20%  style="&quot; &amp; quot;  &amp; amp;  quot;   &amp; amp;  amp;   quot;    &amp; amp;  amp;   amp;    quot;     &amp; amp;  amp;   amp;    amp;     quot;      &amp; amp;  amp;   amp;    amp;     amp;      quot;       &amp; amp;  amp;   amp;    amp;     amp;      amp;       quot;        &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        quot;         &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         quot;          &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          quot;border:none;                                    ;text-align:center&amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          quot;           &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         quot;          &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        quot;         &amp; amp;  amp;   amp;    amp;     amp;      amp;       quot;        &amp; amp;  amp;   amp;    amp;     amp;      quot;       &amp; amp;  amp;   amp;    amp;     quot;      &amp; amp;  amp;   amp;    quot;     &amp; amp;  amp;   quot;    &amp; amp;  quot;   &amp; quot;  &quot; "> {{http://micheldesvignes38.free.fr/ITSarchitep/logos/logoLPSC.jpg||width="180pt"}} ||
||<10%  style="&quot; &amp; quot;  &amp; amp;  quot;   &amp; amp;  amp;   quot;    &amp; amp;  amp;   amp;    quot;     &amp; amp;  amp;   amp;    amp;     quot;      &amp; amp;  amp;   amp;    amp;     amp;      quot;       &amp; amp;  amp;   amp;    amp;     amp;      amp;       quot;        &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        quot;         &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         quot;          &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          quot;border:none;                                    ;text-align:center&amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          quot;           &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         quot;          &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        quot;         &amp; amp;  amp;   amp;    amp;     amp;      amp;       quot;        &amp; amp;  amp;   amp;    amp;     amp;      quot;       &amp; amp;  amp;   amp;    amp;     quot;      &amp; amp;  amp;   amp;    quot;     &amp; amp;  amp;   quot;    &amp; amp;  quot;   &amp; quot;  &quot; "> {{http://smodels.hephy.at/smodelsweb/logo_en.png||width="300pt"}} ||
||<60%  style="&quot; &amp; quot;  &amp; amp;  quot;   &amp; amp;  amp;   quot;    &amp; amp;  amp;   amp;    quot;     &amp; amp;  amp;   amp;    amp;     quot;      &amp; amp;  amp;   amp;    amp;     amp;      quot;       &amp; amp;  amp;   amp;    amp;     amp;      amp;       quot;        &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        quot;         &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         quot;          &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          quot;border:none;                                    ;text-align:center&amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          quot;           &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         quot;          &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        quot;         &amp; amp;  amp;   amp;    amp;     amp;      amp;       quot;        &amp; amp;  amp;   amp;    amp;     amp;      quot;       &amp; amp;  amp;   amp;    amp;     quot;      &amp; amp;  amp;   amp;    quot;     &amp; amp;  amp;   quot;    &amp; amp;  quot;   &amp; quot;  &quot; "> {{http://smodels.hephy.at/images/CCNH-logo.jpg||width="250pt"}} ||
||<60%  style="&quot; &amp; quot;  &amp; amp;  quot;   &amp; amp;  amp;   quot;    &amp; amp;  amp;   amp;    quot;     &amp; amp;  amp;   amp;    amp;     quot;      &amp; amp;  amp;   amp;    amp;     amp;      quot;       &amp; amp;  amp;   amp;    amp;     amp;      amp;       quot;        &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        quot;         &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         quot;          &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          quot;border:none;                                    ;text-align:center&amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         amp;          quot;           &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        amp;         quot;          &amp; amp;  amp;   amp;    amp;     amp;      amp;       amp;        quot;         &amp; amp;  amp;   amp;    amp;     amp;      amp;       quot;        &amp; amp;  amp;   amp;    amp;     amp;      quot;       &amp; amp;  amp;   amp;    amp;     quot;      &amp; amp;  amp;   amp;    quot;     &amp; amp;  amp;   quot;    &amp; amp;  quot;   &amp; quot;  &quot; "> {{http://smodels.hephy.at/smodelsweb/unihh_logo.png||width="250pt"}} ||
