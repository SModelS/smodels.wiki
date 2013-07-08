= SVN =

 * Always write commit messages: {{{ svn commit -m "Added class Test" }}}
 * Write your commit message in the past tense: {{{ "Fixed bug" }}} and not {{{ "Fix bug" }}} or {{{ "Fixes bug" }}}.
 * Messages should be capitalized, short (50 chars or less) summaries.
 * The first word should be a verb (e.g. {{{ "Added" }}}, {{{ "Fixed" }}}, {{{ "Removed" }}}, {{{ "Implemented" }}}).


= Code documentation =

If the name of a method or function alone does not clearly state its meaning, add a docstring. More information on docstrings: [[http://smodels.hephy.at/SMSDecomposition/HowTo.html]]


= Python coding convention =

The general rules are listed in this article: [[http://www.python.org/dev/peps/pep-0008/]]

The most important conventions are the following:

 * 4 spaces per indention level (see [[vim|Suggested settings for Vim]])


== Suggested settings for Vim ==
<<Anchor(vim)>>

To edit Vim's default settings open {{{ ~/.vimrc }}}. Here are some suggested settings:

{{{
syntax on               " activate syntax highlighting
set number              " activate line numbering
set background=dark     " set background to dark
set tabstop=4           " width of TAB set to 4
set shiftwidth=4        " width of indent set to 4
set softtabstop=4       " number of columns of TAB set to 4
set expandtab           " expand TAB to spaces
}}}
