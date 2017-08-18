#format rst
## Please edit system and help pages ONLY in the master wiki!
## For more information, please see MoinMoin:MoinDev/Translation.
## master-page:Unknown-Page
## master-date:Unknown-Date
#acl -All:write Default

HelpForUsers_ > HelpOnEditing_ > HelpOnFormatting

This page describes using the MoinMoin_ wiki syntax (which is the default syntax for a MoinMoin_ based wiki, but not the only one). For other parsers/syntaxes take a look at HelpOnParsers_.

General
-------

* Use one or more blank lines to separate paragraphs.

* Use ``<<BR>>`` macro_ to insert linebreaks into paragraphs.

Typeface
--------

.. Note that in some places we've used backticks here to "escape" the Wiki markup.

<strong class="highlight">.. raw:: html

</strong>[Table not converted]

Colorize text
-------------

Colorizing is enabled in tables without additional macros (see HelpOnTables_). 

.. Or install the macro [[http://moinmo.in/MacroMarket/Color2|Color2]].

Colorize code (Syntax Highlighting)
-----------------------------------

There are several ways to highlight code:

1. Start a special code block containing the parser's name: ``{{{#!parsername``

#. Embed a file attachment bearing a supported extension (such as ``".py"``) with ``{{attachment:test.py}}``

#. Begin a page with the `format processing instruction`_: ``#format parsername``

`Example. <HelpOnFormatting#SyntaxHighlighting>`__

MoinMoin comes with a special parser called highlight_ that is based on Pygments_ internally.

You can use it to highlight many sorts of programming source code, configuration files and other sorts of text files used on computers.

-------------------------



Examples
========

Mixing ''italic'' and '''bold'''
--------------------------------

.. _italic_bold_example:



.. Note that in some places we've used backticks here to "escape" the Wiki markup.

<strong class="highlight">.. raw:: html

</strong>[Table not converted]

Superscript & Subscript
-----------------------

::

   You might recall ''a''^2^ `+` ''b''^2^ `=` ''c''^2^ from your math lessons, unless your head is filled with H,,2,,O.

Result:

You might recall *a*:superscript:`2` ``+`` *b*:superscript:`2` ``=`` *c*:superscript:`2` from your math lessons, unless your head is filled with H:subscript:`2`O.

.. _codeexample:



Code
----

Markup:

::

   {{{
   10 PRINT "Hello, world!"
   20 GOTO 10
   }}}

Result:

::

   10 PRINT "Hello, world!"
   20 GOTO 10

Nesting curly braces
~~~~~~~~~~~~~~~~~~~~

As pointed out on HelpOnParsers_, you can nest multiple levels of curly braces:

Markup:

::

   {{{{
   This is a preformatted text block.
   {{{ with curly braces inside }}}
   }}}}

Result:

::

   This is a preformatted text block.
   {{{ with curly braces inside }}}

.. _SyntaxHighlighting:



Colorized Code
~~~~~~~~~~~~~~

Markup:

::

   {{{#!highlight python
   from colors import palette
   palette.colorize('python')
   }}}

Result:

::

   from colors import palette
   palette.colorize('python')

.. ############################################################################

.. _HelpForUsers: ../HelpForUsers

.. _HelpOnEditing: ../HelpOnEditing

.. _MoinMoin: ../MoinMoin

.. _HelpOnParsers: ../HelpOnParsers

.. _macro: ../HelpOnMacros

.. _Example.: HelpOnFormatting#codeexample

.. _HelpOnTables: ../HelpOnTables

.. _format processing instruction: ../HelpOnProcessingInstructions

.. _highlight: ../HelpOnParsers#The_highlight_parser

.. _Pygments: http://pygments.org/

