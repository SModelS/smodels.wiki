#format rst
## Please edit system and help pages ONLY in the master wiki!
## For more information, please see MoinMoin:MoinDev/Translation.
## master-page:None
## master-date:None

.. contents::

How to create a new page
========================

.. We should test this section with beginners

.. Beginner

You create a new page by visiting the page. If the page does not exists, MoinMoin will suggest to create it. There are several ways to create a new page:

By Adding a link on another page
--------------------------------

1. Edit another page

#. Add a link to the new page, either as a WikiName_ or as ``[[Name With Spaces]]``

#. Save the page and click the new link

#. Click one of the template names

#. Edit your new page and save it

For more information on linking to other pages, see HelpOnLinking_.

By visiting the page
--------------------

.. Can a complete beginner use this?

1. Enter the address of the new page, e.g ``http://example.com/wiki/MyNewPage`` in the browser location box and press Enter

#. Click one of the template names

#. Edit your new page and save it

   |(!)| Might not work on all browsers if the page name contains non ASCII characters.

By using the NewPage macro
--------------------------

If the current page uses the ``NewPage`` macro:

1. Enter the page name in the text box and click "`[[GetText(Create New Page)]]`_"

#. Edit your page and save it

Example:

  `[[NewPage(HelpTemplate)]]`_

The ``NewPage`` macro makes it easy to create new pages in one step by using certain templates or automatically creating a sub page. For more help on the ``NewPage`` macro, see HelpOnMacros_.

By using the GoTo macro
-----------------------

If the current page uses the ``GoTo`` macro:

1. Enter the page name in the text box and click "`[[GetText(Go To Page)]]`_"

#. Click "Create new page"

#. Edit your page and save it

Example:

  `[[GoTo]]`_

Other ways to create pages
--------------------------

.. Advanced

* To learn about creating and using template pages see HelpOnTemplates_.

* To learn more how to set variables see HelpOnVariables_

.. ############################################################################

.. _WikiName: ../WikiName

.. _HelpOnLinking: ../HelpOnLinking

.. _HelpOnMacros: ../HelpOnMacros

.. _HelpOnTemplates: ../HelpOnTemplates

.. _HelpOnVariables: ../HelpOnVariables

