= SModelS deployment =

== Introduction ==
mahogany and rosewood.

== rc file ==

SModelS supports an rc file mechanism, enabled via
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
smsHelpers.Base=os.environ["HOME"]+"/SMS_database/"   
}}}
