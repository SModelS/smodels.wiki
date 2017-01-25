#acl +DeveloperGroup:read,write,revert -All:write,read Default
<<LockedPage()>>


#= Software architecture =

||<#000000>||
||<#00FF00> ''Some parts need further discussion. They are marked with a box like this one.''||
||<#000000>||

== Horizontal structure ==

||<#000000>||
||<#AAFFAA> I suggest a 3-tier architecture. The details depend on the final requirements. (WM)||
||<#000000>||

 * Presentation layer (text output or UI, if necessary)
 * Service layer (only main program if no user interaction)
 * Data access layer (DAO, if complexity demands it)

=== Presentation layer ===

Currently, the main program can only be executed and additional parameters are not being parsed. Although there are several options throughout the program, they are hardcoded and have to be changed by hand. There are basically two ways to improve this behavior:

 1. Parse command line arguments (` argv `)
 1. Implement a simple command line interface to wait for user input (` input `)


||<#000000>||
||<#FFCCFF> I tend to see SMSDecomposition as a library, rather than a program. The current main program is Suchi's routine for running everything, maybe, if Suchi's ok with it, we move the current SMSmain.py to svn/PioneerScan/code/  and replace SMSDecomposition/SMSmain.py with a basic skeleton executable, documenting our default use case in the simplest possible form: take an SLHA file, decompose with the SLHADecomposer, compute the cross sections, check against the experimental results (WW) ||
||<#000000>||


== Vertical structure ==

 * Entities
 * Domain model


== Technologies ==

 * Programming language: Python 2.7
 * Framework: ROOT (http://root.cern.ch)
 * External libraries: 
    * pyslha (http://www.insectnation.org/projects/pyslha)
    * pyfeyn (https://pyfeyn.hepforge.org/)
    * unum (http://home.scarlet.be/be052320/Unum.html)

== Data persistence ==

||<#000000>||
||<#AAFFAA> Are there any benefits in favoring a DBMS over the current file based structure? (WM)||
||<#FFCCFF> I think not: performance is not an issue. The database is actually very small. For 'production', the database is read-only, so we can even cache everything (added a caching feature recently). And I see it as a big plus to be able to access the data with regular unix primitives like grep, cat, cp, etc (WW) ||
||<#AAFFAA> So files it is. ||
||<#000000>||

Data is stored in files directly in the project folder. 
