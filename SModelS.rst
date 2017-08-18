.. image:: attachments_dir/SModelS/banner.png

A tool for interpreting simplified-model results from the LHC
=============================================================

Federico Ambrogi, Sabine Kraml, Suchita Kulkarni, Ursula Laa, Andre Lessa, Veronika Magerl, Wolfgang Magerl, Doris Proschofsky, Jory Sonneveld, Michael Traub, Wolfgang Waltenberger

-------------------------

- <style="&quot;color:#FF3333;font-weight:bold;border:none; &quot;">June 27, 2017: SModelS v1.1.1 is now available for download: <style="border:none; &quot;">'''[[http://smodels.hephy.at/cgi-bin/download.py?version=1.1.1|smodels-v1.1.1.tgz]]''' (includes the v1.1.1 database)
- <style="&quot;color:#FF3333;border:none; &quot;">''Additional tarball containing the converted fastlim database:'' <style="border:none; &quot;">'''[[http://smodels.hephy.at/cgi-bin/download.py?version=1.1.1-fastlim-1.0|smodels-v1.1.1-fastlim-1.0.tgz]]''' (untar it in the smodels-database directory)




* A detailed documentation is available in the `online Manual v1.1.1`_

* You may also want to check the `Release notes`_ and `Known Issues`_

* For questions and comments, send an e-mail to:
   `smodels-users@lists.oeaw.ac.at`_

* To receive updates and announcements, subscribe to smodels-info_.

* **If you use SModelS-v1.1, please cite** the SModelS v1.1 user manual (`arXiv:1701.06586`_), the original SModelS paper (`arXiv:1312.4175`_) as well as the tools used by the code: Pythia6.4, Pythia8, NLL-fast and PySLHA.


* If you use the Fastlim database, please cite Fastlim 1.0:  `arXiv:1402.40492`_ , EPJC74 (2014) 11.

For convenience a .bib file is provided with the code containing all relevant references.
 Likewise, a .bib file is provided in the database folder with references to all the ATLAS and CMS analyses used.

-------------------------



Introduction
------------

SModelS is based on a general procedure to decompose Beyond the Standard Model (BSM) collider signatures presenting a Z:subscript:`2` symmetry into Simplified Model Spectrum (SMS) topologies. Our method provides a way to cast BSM predictions for the LHC in a model independent framework,  which can be directly confronted with the relevant experimental constraints.  Our concrete implementation currently focusses on supersymmetry searches with missing energy, for which a large variety of SMS results from ATLAS and CMS are available. The main ingredients are

* the decomposition of the BSM spectrum into SMS topologies

* a database of experimental SMS results

* the interface between decomposition and results database (to check limits)

   |SModelS working scheme|

SModelS-v1.1.0 reference
------------------------

* **SModelS v1.1 user manual**
   Federico Ambrogi, Sabine Kraml, Suchita Kulkarni, Ursula Laa, Andre Lessa, Veronika Magerl, Jory Sonneveld, Michael Traub, Wolfgang Waltenberger
  `arXiv:1701.06586`_

Original SModelS paper
----------------------

* **SModelS: a tool for interpreting simplified-model results from the LHC and its application to supersymmetry**
   Sabine Kraml, Suchita Kulkarni, Ursula Laa, Andre Lessa,  Wolfgang Magerl, Doris Proschofsky, Wolfgang Waltenberger
   `arXiv:1312.4175`_`EPJC May 2014, 74:2868`_

-------------------------



Code and Database updates
-------------------------

* For code and database releases, see Download_.

Experimental results in the database
------------------------------------

* Here's the `list of analyses contained in the v1.1.1 database`_

* Same as above but `including superseded analyses`_

* Pretty `validation plots`_ for all analyses  

* We also provide an `SMS dictionary`_ explaining the Tx names used by SModelS

Publications and Talks
----------------------

See the `publications and talks`_ page

SMS wishlist
------------

A wishlist regarding the presentation of SMS results was worked out at the 2013 Les Houches workshop, see `this page`_.

For developers (internal)
-------------------------

Developers please visit the DevelopersPage_.

<strong class="highlight">.. raw:: html

</strong>[Table not converted]

.. ############################################################################

.. _smodels-v1.1.1.tgz: http://smodels.hephy.at/cgi-bin/download.py?version=1.1.1

.. _smodels-v1.1.1-fastlim-1.0.tgz: http://smodels.hephy.at/cgi-bin/download.py?version=1.1.1-fastlim-1.0

.. _online Manual v1.1.1: http://smodels.hephy.at/docs/v1.1.1/manual/build/html/

.. _Release notes: http://smodels.hephy.at/downloads/ReleaseNotes111

.. _Known Issues: http://smodels.hephy.at/downloads/KnownIssuesv111

.. _smodels-users@lists.oeaw.ac.at: mailto:smodels-users@lists.oeaw.ac.at

.. _smodels-info: https://lists.oeaw.ac.at/mailman/listinfo/smodels-info

.. _`arXiv:1701.06586`: http://arxiv.org/abs/arXiv:1701.06586

.. _`arXiv:1312.4175`: http://arxiv.org/abs/arXiv:1312.4175

.. _`arXiv:1402.40492`: http://arxiv.org/abs/arXiv:1402.40492

.. _`EPJC May 2014, 74:2868`: http://link.springer.com/article/10.1140/epjc/s10052-014-2868-5

.. _Download: ../PreviousCodeReleases

.. _list of analyses contained in the v1.1.1 database: ../ListOfAnalysesv111

.. _including superseded analyses: ../ListOfAnalysesWithSuperseded

.. _validation plots: ../Validationv111

.. _SMS dictionary: ../SmsDictionary

.. _publications and talks: ../SmodelsTalks

.. _this page: http://phystev.in2p3.fr/wiki/2013:groups:np:susysms

.. _DevelopersPage: ../DevelopersPage

.. |SModelS working scheme| image:: http://smodels.hephy.at/smodelsweb/scheme.png

