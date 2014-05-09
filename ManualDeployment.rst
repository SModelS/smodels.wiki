#acl +DeveloperGroup:read,write,revert -All:write,read Default 
<<ManualPage()>>

= SModelS deployment =

== Introduction ==
mahogany and rosewood.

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
smsHelpers.base=os.environ["HOME"]+"/SMS_database/"   
}}}
