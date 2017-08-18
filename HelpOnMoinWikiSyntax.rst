#format rst
## Please edit system and help pages ONLY in the master wiki!
## For more information, please see MoinMoin:MoinDev/Translation.
## page was renamed from SyntaxReference
## master-page:Unknown-Page
## master-date:Unknown-Date

This page aims to introduce the most important elements of MoinMoin_'s syntax at a glance, showing first the markup verbatim and then how it is rendered by the wiki engine. Additionally, you'll find links to the relative help pages. Please note that some of the features depend on your configuration.

.. contents::

Headings and table of contents
==============================

**see:** HelpOnHeadlines_

::

   Table of contents:
   <<TableOfContents()>>

   Table of contents (up to 2nd level headings only):
   <<TableOfContents(2)>>

   = heading 1st level =
   == heading 2nd level ==
   === heading 3rd level ===
   ==== heading 4th level ====
   ===== heading 5th level =====
   ====== no heading 6th level ======

Table of contents: .. contents::

Table of contents (up to 2nd level headings only): .. contents:: :depth: 2

heading 1st level
=================

heading 2nd level
-----------------

heading 3rd level
~~~~~~~~~~~~~~~~~

heading 4th level
:::::::::::::::::

heading 5th level
,,,,,,,,,,,,,,,,,

no heading 6th level
,,,,,,,,,,,,,,,,,,,,

Text Formatting
===============

**see:** HelpOnFormatting_

<strong class="highlight">.. raw:: html

</strong>[Table not converted]

Hyperlinks
==========

**see:** HelpOnLinking_

Internal Links
--------------

<strong class="highlight">.. raw:: html

</strong>[Table not converted]

External Links
--------------

<strong class="highlight">.. raw:: html

</strong>[Table not converted]

Avoid or Limit Automatic Linking
--------------------------------

<strong class="highlight">.. raw:: html

</strong>[Table not converted]

Drawings
========

**see:** HelpOnDrawings_

TWikiDraw
---------

  `myexample.tdraw`_

AnyWikiDraw
-----------

  `myexample.adraw`_

Blockquotes and Indentations
============================

::

    indented text
     text indented to the 2nd level

  indented text

    text indented to the 2nd level

Lists
=====

**see:** HelpOnLists_

Unordered Lists
---------------

::

    * item 1

    * item 2 (preceding white space)
     * item 2.1
      * item 2.1.1
    * item 3
     . item 3.1 (bulletless)
    . item 4 (bulletless)
     * item 4.1
      . item 4.1.1 (bulletless)

* item 1

* item 2 (preceding white space)

  * item 2.1

    * item 2.1.1

* item 3

    item 3.1 (bulletless)

  item 4 (bulletless)

  * item 4.1

      item 4.1.1 (bulletless)

Ordered Lists
-------------

with Numbers
~~~~~~~~~~~~

::

    1. item 1
      1. item 1.1
      1. item 1.2
    1. item 2

1. item 1

   1. item 1.1

   #. item 1.2

#. item 2

with Roman Numbers
~~~~~~~~~~~~~~~~~~

::

    I. item 1
      i. item 1.1
      i. item 1.2
    I. item 2

I. item 1

   i. item 1.1

   #. item 1.2

#. item 2

with Letters
~~~~~~~~~~~~

::

    A. item A
      a. item A. a)
      a. item A. b)
    A. item B

A. item A

   a. item A. a)

   #. item A. b)

#. item B

Definition Lists
----------------

::

    term:: definition
    object::
    :: description 1
    :: description 2

term  definition

object
  description 1

  description 2

Horizontal Rules
================

**see:** HelpOnRules_

::

   ----
   -----
   ------
   -------
   --------
   ---------
   ----------

-------------------------



-------------------------



-------------------------



-------------------------



-------------------------



-------------------------



-------------------------



Tables
======

**see:** HelpOnTables_

Tables
------

::

   ||'''A'''||'''B'''||'''C'''||
   ||1      ||2      ||3      ||

[Table not converted]

Cell Width
----------

::

   ||minimal width ||<99%>maximal width ||

[Table not converted]

Spanning Rows and Columns
-------------------------

::

   ||<|2> cell spanning 2 rows ||cell in the 2nd column ||
   ||cell in the 2nd column of the 2nd row ||
   ||<-2> cell spanning 2 columns ||
   ||||use empty cells as a shorthand ||

<strong class="highlight">.. raw:: html

</strong>[Table not converted]

Alignment of Cell Contents
--------------------------

::

   ||<^|3> top (combined) ||<:99%> center (combined) ||<v|3> bottom (combined) ||
   ||<)> right ||
   ||<(> left ||

<strong class="highlight">.. raw:: html

</strong>[Table not converted]

Coloured Table Cells
--------------------

::

   ||<#0000FF> blue ||<#00FF00> green    ||<#FF0000> red    ||
   ||<#00FFFF> cyan ||<#FF00FF> magenta  ||<#FFFF00> yellow ||

<strong class="highlight">.. raw:: html

</strong>[Table not converted]

HTML-like Options for Tables
----------------------------

::

   ||A ||<rowspan="2"> like <|2> ||
   ||<bgcolor="#00FF00"> like <#00FF00> ||
   ||<colspan="2"> like <-2>||

[Table not converted]

Macros and Variables
====================

Macros
------

**see:** HelpOnMacros_

* .. _anchorname:

  ``<<Anchor(anchorname)>>`` inserts a link anchor ``anchorname``

* ``<<BR>>`` inserts a hard line break

* ``<<FootNote(Note)>>`` inserts a footnote saying ``Note``

* ``<<Include(HelpOnMacros/Include)>>`` inserts the contents of the page ``HelpOnMacros/Include`` inline

* ``<<MailTo(user AT example DOT com)>>`` obfuscates the email address ``user@example.com`` to users not logged in

Variables
---------

**see:** HelpOnVariables_

* ``@````SIG````@`` inserts your login name and timestamp of modification

* ``@````TIME````@`` inserts date and time of modification

Smileys and Icons
=================

**see:** HelpOnSmileys_ `[[ShowSmileys]]`_

Parsers
=======

**see:** HelpOnParsers_

Verbatim Display
----------------

::

   {{{
   def hello():
       print "Hello World!"
   }}}

::

   def hello():
       print "Hello World!"

Syntax Highlighting
-------------------

::

   {{{#!highlight python
   def hello():
       print "Hello World!"
   }}}

::

   def hello():
       print "Hello World!"

Using the wiki parser with css classes
--------------------------------------

::

   {{{#!wiki red/solid
   This is wiki markup in a '''div''' with __css__ `class="red solid"`.
   }}}

This is wiki markup in a **div** with :underline:`css` ``class="red solid"``.

Admonitions
===========

**see:** `HelpOnAd##`_ *Please edit system and help pages ONLY in the master wiki!

.. For more information, please see MoinMoin:MoinDev/Translation.

.. page was renamed from SyntaxReference

.. master-page:Unknown-Page

.. master-date:Unknown-Date

#acl -All:write Default #format wiki #language en

This page aims to introduce the most important elements of* MoinMoin_*'s syntax at a glance, showing first the markup verbatim and then how it is rendered by the wiki engine. Additionally, you'll find links to the relative help pages. Please note that some of the features depend on your configuration.

.. contents::

Headings and table of contents
==============================*

**see:** HelpOnHeadlines_

*::

Table of contents:
<<TableOfContents()>>

Table of contents (up to 2nd level headings only):
<<TableOfContents(2)>>

= heading 1st level =
== heading 2nd level ==
=== heading 3rd level ===
==== heading 4th level ====
===== heading 5th level =====
====== no heading 6th level ======

Table of contents: .. contents::

Table of contents (up to 2nd level headings only): .. contents:: :depth: 2

heading 1st level
=================

heading 2nd level
-----------------

heading 3rd level
~~~~~~~~~~~~~~~~~

heading 4th level
:::::::::::::::::

heading 5th level
,,,,,,,,,,,,,,,,,

no heading 6th level
,,,,,,,,,,,,,,,,,,,,

Text Formatting
===============*

**see:** HelpOnFormatting_

*.. raw:: html

.. raw:: html

*.. raw:: html

.. raw:: html*

 **Markup**

 **Result**  

  ``''italic''``    

 italic      

  ``'''bold'''``    

 **bold**      

  ```monospace```

 ``monospace`` 

  ``{{{code}}}``    

 ``code``      

  ``__underline__`` 

 :underline:`underline`  

  ``^super^script`` 

 :superscript:`super`*script*   

  ``,,sub,,script`` 

 :subscript:`sub`*script*   

  ``~-smaller-~``   

 :small:`smaller`    

  ``~+larger+~``    

 :big:`larger`      

 ``--(stroke)--``   

 :strike:`stroke`[Table not converted]

Hyperlinks
==========*

**see:** HelpOnLinking_

*Internal Links
--------------

.. raw:: html

.. raw:: html

*.. raw:: html

.. raw:: html*

 **Markup**

 **Result**

 ``FrontPage``

 FrontPage_

 ``[[FrontPage]]``

 FrontPage_

 ``HelpOnEditing/SubPages``

 `HelpOnEditing/SubPages`_

 ``/SubPage``

 `/SubPage`_

 ``../SiblingPage``

 `../SiblingPage`_

 ``[[FrontPage|named link]]``

 `named link`_

 ``[[#anchorname]]``

 `#anchorname`_

 ``[[#anchorname|description]]``

 description_

 ``[[PageName#anchorname]]``

 `PageName#anchorname`_

 ``[[PageName#anchorname|description]]``

 `description <../PageName#anchorname>`__

 ``[[attachment:filename.txt]]``

 `attachment:filename.txt`_*filename.txt*`attachment:None`_[Table not converted]

External Links
--------------

.. raw:: html

.. raw:: html

*.. raw:: html

.. raw:: html*

 **Markup**

 **Result**

 ``http://moinmo.in/``

 http://moinmo.in/

 ``[[http://moinmo.in/]]``

 http://moinmo.in/

 ``[[http://moinmo.in/|MoinMoin Wiki]]``

 `MoinMoin Wiki`_

 ``[[http://static.moinmo.in/logos/moinmoin.png]]``

 http://static.moinmo.in/logos/moinmoin.png

 ``{{http://static.moinmo.in/logos/moinmoin.png}}``

 *http://static.moinmo.in/logos/moinmoin.png*

 ``[[http://static.moinmo.in/logos/moinmoin.png|moinmoin.png]]``

 `moinmoin.png`_

 ``MeatBall:InterWiki``

 InterWiki_

 ``[MeatBall:InterWiki|InterWiki page on MeatBall]]``

 `InterWiki page on MeatBall`_

 ``[[file://///server/share/filename%20with%20spaces.txt|link to filename.txt]]``

 `link to file filename with spaces.txt`_

 ``user@example.com``

 `user@example.com`_[Table not converted]

Avoid or Limit Automatic Linking
--------------------------------

.. raw:: html

.. raw:: html

*.. raw:: html

.. raw:: html*

 **Markup**

 **Result**

 ``Wiki''''''Name``

 *Wiki**Name*

 ``Wiki````Name``

 *Wiki**Name*

 ``!WikiName``

 *WikiName*

 ``WikiName''''''s``

 WikiName_*s*

 ``WikiName``s``

 WikiName_*s*

 ``http://www.example.com``

 ``http://www.example.com``

 ``[[http://www.example.com/]]notlinked``

 http://www.example.com/[Table not converted]

Drawings
========*

**see:** HelpOnDrawings_

  *TWikiDraw
  ---------*

    `myexample.tdraw`_

  *AnyWikiDraw
  -----------*

    `myexample.adraw`_

*Blockquotes and Indentations
============================

::

 indented text
  text indented to the 2nd level

  indented text

  text indented to the 2nd level

Lists
=====*

**see:** HelpOnLists_

*Unordered Lists
---------------

::

 * item 1

 * item 2 (preceding white space)
  * item 2.1
   * item 2.1.1
 * item 3
  . item 3.1 (bulletless)
 . item 4 (bulletless)
  * item 4.1
   . item 4.1.1 (bulletless)

* item 1

* item 2 (preceding white space)

* item 2.1

* item 2.1.1

* item 3

  item 3.1 (bulletless)

  item 4 (bulletless)

* item 4.1

  item 4.1.1 (bulletless)

Ordered Lists
-------------

with Numbers
~~~~~~~~~~~~

::

 1. item 1
   1. item 1.1
   1. item 1.2
 1. item 2

1. item 1

1. item 1.1

#. item 1.2

#. item 2

with Roman Numbers
~~~~~~~~~~~~~~~~~~

::

 I. item 1
   i. item 1.1
   i. item 1.2
 I. item 2

I. item 1

i. item 1.1

#. item 1.2

#. item 2

with Letters
~~~~~~~~~~~~

::

 A. item A
   a. item A. a)
   a. item A. b)
 A. item B

A. item A

a. item A. a)

#. item A. b)

#. item B

Definition Lists
----------------

::

 term:: definition
 object::
 :: description 1
 :: description 2

term
definition

object

description 1

description 2

Horizontal Rules
================*

**see:** HelpOnRules_

*::

----
-----
------
-------
--------
---------
----------

-------------------------



-------------------------



-------------------------



-------------------------



-------------------------



-------------------------



-------------------------



Tables
======*

**see:** HelpOnTables_

*Tables
------

::

||'''A'''||'''B'''||'''C'''||
||1      ||2      ||3      ||

**A**

**B**

**C**[Table not converted]

Cell Width
----------

::

||minimal width ||<99%>maximal width ||

[Table not converted]

Spanning Rows and Columns
-------------------------

::

||<|2> cell spanning 2 rows ||cell in the 2nd column ||
||cell in the 2nd column of the 2nd row ||
||<-2> cell spanning 2 columns ||
||||use empty cells as a shorthand ||

.. raw:: html

[Table not converted]

Alignment of Cell Contents
--------------------------

::

||<^|3> top (combined) ||<:99%> center (combined) ||<v|3> bottom (combined) ||
||<)> right ||
||<(> left ||

.. raw:: html

.. raw:: html

[Table not converted]

Coloured Table Cells
--------------------

::

||<#0000FF> blue ||<#00FF00> green    ||<#FF0000> red    ||
||<#00FFFF> cyan ||<#FF00FF> magenta  ||<#FFFF00> yellow ||

.. raw:: html

[Table not converted]

HTML-like Options for Tables
----------------------------

::

||A ||<rowspan="2"> like <|2> ||
||<bgcolor="#00FF00"> like <#00FF00> ||
||<colspan="2"> like <-2>||

[Table not converted]

Macros and Variables
====================

Macros
------*

**see:** HelpOnMacros_

  ** .. _anchorname:*

  ``<<Anchor(anchorname)>>`` *inserts a link anchor* ``anchorname``

  *** ``<<BR>>`` *inserts a hard line break

  ** ``<<FootNote(Note)>>`` *inserts a footnote saying* ``Note``

  *** ``<<Include(HelpOnMacros/Include)>>`` *inserts the contents of the page* ``HelpOnMacros/Include`` *inline

  ** ``<<MailTo(user AT example DOT com)>>`` *obfuscates the email address* ``user@example.com`` *to users not logged in

Variables
---------*

**see:** HelpOnVariables_

  *** ``@````SIG````@`` *inserts your login name and timestamp of modification

  ** ``@````TIME````@`` *inserts date and time of modification

Smileys and Icons
=================*

**see:** HelpOnSmileys_ *`[[ShowSmileys]]`_

Parsers
=======*

**see:** HelpOnParsers_

*Verbatim Display
----------------

::

{{{
def hello():
    print "Hello World!"
}}}

::

def hello():
    print "Hello World!"

Syntax Highlighting
-------------------

::

{{{#!highlight python
def hello():
    print "Hello World!"
}}}

::

def hello():
    print "Hello World!"

Using the wiki parser with css classes
--------------------------------------

::

{{{#!wiki red/solid
This is wiki markup in a '''div''' with __css__ `class="red solid"`.
}}}

This is wiki markup in a* **div** *with* :underline:`css` ``class="red solid"``*.

Admonitions
===========*

**see:** HelpOnAdmonitions_

*::

{{{#!wiki caution
'''Don't overuse admonitions'''

Admonitions should be used with care. A page riddled with admonitions will look restless and will be harder to follow than a page where admonitions are used sparingly.
}}}*

**Don't overuse admonitions**

*Admonitions should be used with care. A page riddled with admonitions will look restless and will be harder to follow than a page where admonitions are used sparingly.

Comments
========*

**see:** HelpOnComments_

*::

Click on "Comments" in edit bar to toggle the /* comments */ visibility.

Click on "Comments" in edit bar to toggle the comments visibility.

::

{{{#!wiki comment/dotted
This is a wiki parser section with class "comment dotted" (see HelpOnParsers).

Its visibility gets toggled the same way.
}}}

This is a wiki parser section with class "comment dotted" (see* HelpOnParsers_*).

Its visibility gets toggled the same way.

monitions*

::

   {{{#!wiki caution
   '''Don't overuse admonitions'''

   Admonitions should be used with care. A page riddled with admonitions will look restless and will be harder to follow than a page where admonitions are used sparingly.
   }}}

**Don't overuse admonitions**

Admonitions should be used with care. A page riddled with admonitions will look restless and will be harder to follow than a page where admonitions are used sparingly.

Comments
========

**see:** HelpOnComments_

::

   Click on "Comments" in edit bar to toggle the /* comments */ visibility.

Click on "Comments" in edit bar to toggle the comments visibility.

::

   {{{#!wiki comment/dotted
   This is a wiki parser section with class "comment dotted" (see HelpOnParsers).

   Its visibility gets toggled the same way.
   }}}

This is a wiki parser section with class "comment dotted" (see HelpOnParsers_).

Its visibility gets toggled the same way.

.. ############################################################################

.. _MoinMoin: ../MoinMoin

.. _HelpOnHeadlines: ../HelpOnHeadlines

.. _HelpOnFormatting: ../HelpOnFormatting

.. _HelpOnLinking: ../HelpOnLinking

.. _FrontPage:
.. _named link: ../FrontPage

.. _HelpOnEditing/SubPages: ../HelpOnEditing/SubPages

.. _#anchorname:
.. _description: HelpOnMoinWikiSyntax#anchorname

.. _PageName#anchorname: ../PageName#anchorname

.. _MoinMoin Wiki: http://moinmo.in/

.. _moinmoin.png: http://static.moinmo.in/logos/moinmoin.png

.. _InterWiki:
.. _InterWiki page on MeatBall: ../wiki:MeatBall:InterWiki

.. _link to file filename with spaces.txt: file://///servername/share/full/path/to/file/filename%20with%20spaces.txt

.. _user@example.com: mailto:user@example.com

.. _WikiName: ../WikiName

.. _HelpOnDrawings: ../HelpOnDrawings

.. _myexample.tdraw: drawing:myexample.tdraw

.. _myexample.adraw: drawing:myexample.adraw

.. _HelpOnLists: ../HelpOnLists

.. _HelpOnRules: ../HelpOnRules

.. _HelpOnTables: ../HelpOnTables

.. _HelpOnMacros: ../HelpOnMacros

.. _HelpOnVariables: ../HelpOnVariables

.. _HelpOnSmileys: ../HelpOnSmileys

.. _HelpOnParsers: ../HelpOnParsers

.. _HelpOnAd##: ../HelpOnAd#

.. _HelpOnAdmonitions: ../HelpOnAdmonitions

.. _HelpOnComments: ../HelpOnComments

