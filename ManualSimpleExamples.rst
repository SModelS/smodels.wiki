#acl +DeveloperGroup:read,write,revert -All:write,read Default 
<<ManualPage()>>

== SModelS Manual: simple examples ==

=== write NLL cross sections to SLHA file ===
Consider you have an SLHA file, and all you want is add some XSECTION blocks to the SLHA file.
In case XSECTION blocks exist already in the SLHA file, nothing is done!

Compute NLL cross sections for 8 TeV, simulating a 1000 events:
{{{#!highlight python
from smodels.tools import xsecComputer
from smodels.tools.physicsUnits import TeV                                            
from smodels.tools.xsecComputer import NLL
xsecs = xsecComputer.computeXSec(8*TeV, NLL, 1000, slhafile)
xsecComputer.addXSecToFile(xsecs, slhafile)
}}}

=== write LO and NLL cross sections to SLHA file  ===
Read an SLHA file, simulate 1000 events, compute LO cross section with the 1000 events.
Compute NLL cross sections without the need to rerun pythia. Write both LO and NLL cross sections
back into file.

FIXME missing.
