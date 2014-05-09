#acl +DeveloperGroup:read,write,revert -All:write,read Default 
{{http://smodels.hephy.at/images/lock.jpg}}

== SModelS Manual: simple examples ==

=== Read an SLHA file, compute NLL cross sections, write them back into the SLHA file ===

{{{#!highlight python
from smodels.tools import xsecComputer
from smodels.tools.physicsUnits import TeV                                            
from smodels.tools.xsecComputer import NLL
xsecs=xsecComputer.computeXSec(8*TeV,NLL,1000, slhafile )
xsecComputer.addXSecToFile ( xsecs, slhafile )
}}}
