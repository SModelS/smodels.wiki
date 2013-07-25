= Development guidelines =

||<#000000>||
||<#00FF00> ''Some parts need further discussion. They are marked with a box like this one.''||
||<#000000>||

<<TableOfContents()>>


== SVN ==

Get the repository:

  `svn checkout svn+ssh://models.hephy.at/home/svnuser/SMSDecomposition`

If your local username is different to the remote one on models:

  `svn checkout svn+ssh://username@models.hephy.at/home/svnuser/SMSDecomposition`

=== Committing ===

 * Always write commit messages: ` svn commit -m "Added class Test" `
 * Write your commit message in the past tense: ` "Fixed bug" ` and not ` "Fix bug" ` or ` "Fixes bug" `.
 * Messages should be capitalized, short (50 chars or less) summaries.
 * The first word should be a verb (e.g. ` "Added" `, ` "Fixed" `, ` "Removed" `, ` "Implemented" `).

||<#000000>||
||<#AAFFAA> Git favors messages in imperative over past tense, as it matches the style of Git's internal log. I think it's more ''natural'' to write in past tense as it states what the person who wrote the commit message ''has'' done and not ''is'' doing right now (or what should be done). (WM)||
||<#FFCCFF> Past tense seems to me more natural than imperative (WW).||
||<#000000>||


== Code documentation ==

If the name of a method or function alone does not clearly state its meaning, add a docstring. More information on docstrings: [[http://smodels.hephy.at/SMSDecomposition/HowTo.html]]


== Python coding conventions ==

||<#000000>||
||<#FFFF00>||
||<#000000>||
||<#FFFF00> '''IMPORTANT:''' These coding conventions do '''NOT''' yet apply!||
||<#000000>||
||<#FFFF00>||
||<#000000>||

The general rules are listed in this article: [[http://www.python.org/dev/peps/pep-0008/]]

Here's an overview of the most important rules.

=== General rules ===

 * Always use ` self ` for the first argument to instance methods.
 * 4 spaces per indention level (see [[#vim|Suggested settings for Vim]]).


=== Naming conventions ===

|| ''Entity'' || ''Rule'' || ''Example'' ||
|| '''Packages and modules''' || Modules should have short, all-lowercase names. --(Underscores)-- Lower camelCase can be used in the module name if it improves readability. Python packages should also have short, all-lowercase names, although the use of --(underscores)-- lower camelCase is discouraged. || `smsDataObjects` ||
|| '''Classes''' || Almost without exception, class names use the ''upper `CamelCase`'' convention. Classes for internal use have a leading underscore in addition. || `ClusterOutput` ||
|| '''Functions''' || Function names should be lowercase, with --(words separated by underscores)-- lower camelCase as necessary to improve readability. || `someFunction(self)` ||
|| '''Methods''' || Same as functions. Use one leading underscore for pseudo private methods and instance variables. || `_privateMethod(self)` ||
|| '''Global variables''' || Same as functions. || `someVariable = 0` ||
|| '''Constants''' || Constants are usually defined on a module level and written in all capital letters with underscores separating words. || `SPEED_OF_LIGHT = 299792458` ||

==== Summary ====

`packagename, moduleName, ClassName, functionName, methodName, _privateMethodName, variableName, _privateVariableName, CONSTANT_NAME`

||<#000000>||
||<#AAFFAA> [[http://www.python.org/dev/peps/pep-0008/|PEP 8]] favors underscores over camel case. As I ''grew up'' with Java, I'm more used to camel case and still think it's more appealing. (WM)||
||<#FFCCFF> We've used camel case throughout, so I propose we stick with it (WW). ||
||<#AAFFAA> I've changed the conventions. They all use camelCase now. Packages and modules should still be all lowercase. (WM) ||
||<#000000>||



=== Code layout ===

{{{
Yes: import os
     import sys

No:  import sys, os
}}}

It's okay to say this though:

{{{
from subprocess import Popen, PIPE
}}}


=== Whitespace ===

{{{
Yes: spam(ham[1], {eggs: 2})
No:  spam( ham[ 1 ], { eggs: 2 } )
}}}

{{{
Yes: if x == 4: print x, y; x, y = y, x
No:  if x == 4 : print x , y ; x , y = y , x
}}}

{{{
Yes: spam(1)
No:  spam (1)
}}}

{{{
Yes: dict['key'] = list[index]
No:  dict ['key'] = list [index]
}}}

{{{
Yes: x = 1
     y = 2
     long_variable = 3

No:  x             = 1
     y             = 2
     long_variable = 3
}}}

{{{
Yes:                   No:

i = i + 1              i=i+1
submitted += 1         submitted +=1
x = x*2 - 1            x = x * 2 - 1
hypot2 = x*x + y*y     hypot2 = x * x + y * y
c = (a+b) * (a-b)      c = (a + b) * (a - b)
}}}

{{{
Yes: def complex(real, imag=0.0):
         return magic(r=real, i=imag)

No:  def complex(real, imag = 0.0):
         return magic(r = real, i = imag)
}}}

=== Suggested settings for Vim ===
<<Anchor(vim)>>

To edit Vim's default settings open ` ~/.vimrc `. Here are some suggested settings:

{{{
syntax on               " activate syntax highlighting
set number              " activate line numbering
set background=dark     " set background to dark
set tabstop=4           " width of TAB set to 4
set shiftwidth=4        " width of indent set to 4
set softtabstop=4       " number of columns of TAB set to 4
set expandtab           " expand TAB to spaces
}}}
