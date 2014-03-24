= Wolfgang Magerl =

== TODO ==
 * make smodels comply with our naming conventions, and indentation convention
 * make sure all methods have meaningful names
 * test everything with python 3.0. We want python3.0 '''and''' 2.x compliance.
 * we also want sphinx documentation for smodels-tools. 
 * smsHelpers currently uses Globals. Can you please remove the this?

== Done ==
 * we want sphinx documentation also for the develop branch, e.g. http://smodels.hephy.at/develop/documentation
 * fix how we create logger objects. I am doing it differently now. Please convince me that your way is the better one.
 * one of your more recent commits broke the border feature of asciiGraph.py (try asciiGraph.py -b) please fix.
 * can we have a logger that works with html? This will imply that all logging output
   starts with <log> and ends with </log>. Can we have this?
