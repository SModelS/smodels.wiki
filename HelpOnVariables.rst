#format rst
## Please edit system and help pages ONLY in the master wiki!
## For more information, please see MoinMoin:MoinDev/Translation.
## master-page:Unknown-Page
## master-date:Unknown-Date

This page tells you more how you can use variables in wiki pages. This is especially helpful within templates_, but also on "normal" wiki pages (like for signing a contribution).

.. contents::

Predefined Variables
--------------------

The following variables are substituted when a page is saved. **Note that they will appear unreplaced in the preview!**

[Table not converted]

Defining New Variables
----------------------

If the builtin variables are not enough, you can define new variables by creating a sub-page of your home page with a dictionary of variables in it.  For example, if your username is JohnDoe, you would create page ``JohnDoe/MyDict`` with the content like:

::

    VAR1:: some random text
    VAR2:: use ''any'' wiki markup

Then, whenever you edit a page, you can use ``@VAR1@`` or ``@VAR2`` to expand to the text in that dictionary.  (Note that the lines in a dictionary must start with *exactly* one space.)

Getting Variables
-----------------

At Every Page Refresh
~~~~~~~~~~~~~~~~~~~~~

You can use these values using the ``GetVal`` macro:

::

   <<GetVal(WikiDict,var1)>> <<GetVal(WikiDict,var2)>> <<GetVal(WikiDict,var3)>>

Renders as:

`[[GetVal(WikiDict,var1)]]`_ `[[GetVal(WikiDict,var2)]]`_ `[[GetVal(WikiDict,var3)]]`_

When Saving the Page
~~~~~~~~~~~~~~~~~~~~

If the variables are set on UserName/MyDict (UserName must of course be replaced as appropriate), you can get the variables when saving any page with @var1@, @var2@, ...etc. instead of the ``GetVal`` macro. 

-------------------------



|/!/| Note that data in dict pages is cached and does not require opening and parsing the page file for each access to the value. In CGI, the value is fetched from a pickle, in long running process, the pickle is loaded once and then the value is accessed from memory.

|/!/| Note that saving template pages and using preview does *not* expand variables. Other than that, variable expansion is very global and happens anywhere on the page, including code displays, comments, processing instructions and other "special" areas of a page you might think are excluded.

.. ############################################################################

.. _templates: ../HelpOnTemplates

.. _HelpOnPageCreation: ../HelpOnPageCreation

.. _TheAnarcat: ../TheAnarcat

