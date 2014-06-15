#acl +DeveloperGroup:read,write,revert -All:write,read Default 
<<ManualPage()>>

= SModelS deployment =

== Introduction ==
mahogany and rosewood.

== Dependencies ==
The following is a list of tools used by SModelS:

 * pyslha
 * nllfast 1.2, 2.1, 3.0, 4.0, 5.0
 * pythia 6.4.27
 * unum
 * FIXME ....

talk about the fact that they all ship with smodels, etc etc

Optional stuff:

 * python-tables, if you want to use IO, ....



== User-specific configuration file ==

SModelS supports a user-specific 'rc' file mechanism, enabled via
{{{#!highlight python
from smodels.tools import rcFile
}}}

If ~/.smodelsrc is found, it is executed as python code. 
A sample smodelsrc file can be found under smodels/etc/.

{{{#!highlight python
# copy this file to ~/.smodelsrc                                                      
                                                                                      
from smodels.experiment import smsHelpers                                             
import os                                                                             
                                                                                      
## this defines where the database resides                                                          
smsHelpers.base = os.environ["HOME"] + "/SMS_database/"   
}}}
