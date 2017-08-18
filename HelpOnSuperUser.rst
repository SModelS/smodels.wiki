#format rst
## Please edit system and help pages ONLY in the master wiki!
## For more information, please see MoinMoin:MoinDev/Translation.
## page was renamed from SuperUser
## master-page:Unknown-Page
## master-date:Unknown-Date
#acl -All:write Default

A **SuperUser** is a user with the permission to do wiki-wide operations like:

* Use despam action to mass revert edits of some user (see HelpOnSpam_).

* Use the SystemAdmin macro (see HelpOnMacros_).

* Use SystemInfo macro (see HelpOnMacros_), showing more details than for a non-privileged user.

* Use WikiConfig macro (see HelpOnMacros_), showing configuration details of the wiki.

* Make full backups.

* Install software, install packages (see HelpOnPackageInstaller_).

* Install language packages via LanguageSetup_.

* In their settings screen, they have a list of other users they can temporarily "become" in order to e.g. help those users or even disable their account. Logging out returns to the superuser account (see HelpOnUserHandling_).

|(!)| Do not confuse a superuser with someone having the "admin" ACL right. The "admin" ACL right just means to be able to set/change/remove ACLs on some or all pages, while being superuser means to be able to do the above mentioned stuff - globally.

The people being superuser need to be much more trusted (than people with "admin" ACL right) due to this - usually the ones who install the wiki put themselves into the ``superuser`` list in the wiki config (see HelpOnConfiguration_).

.. ############################################################################

.. _HelpOnSpam: ../HelpOnSpam

.. _HelpOnMacros: ../HelpOnMacros

.. _HelpOnPackageInstaller: ../HelpOnPackageInstaller

.. _LanguageSetup: ../LanguageSetup

.. _HelpOnUserHandling: ../HelpOnUserHandling

.. _HelpOnConfiguration: ../HelpOnConfiguration

