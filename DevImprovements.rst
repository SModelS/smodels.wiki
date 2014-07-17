## page was renamed from DevImprovenents
#acl +DeveloperGroup:read,write,revert -All:write,read Default 
<<ManualPage()>>

This page contains suggestions/brain storming section for the develop version. 
== TODO ==
 * Make the branch ordering in Elements proper. I get Element is: {{{[[[ta+],[ta-]],[[ta+],[nu]]]}}} and Element is: {{{[[[ta+],[ta-]],[[nu],[ta+]]]}}} as two distinct elements. They are the same thing. 
 * Add units to cross-sections in the SLHA XSEC block. 
 * Format the onscreen output to Exp format. 
 * Accommodate stop -> charm + neutralino results by redefining particle dictionary for jets. 
 * {{{smodels.experiment.smsInterpolation:}}} error messages should be removed. They appear only for no extrapolation type of error, which is a bit misleading. What happens to other types of errors? e.g. masses out of range?
 * Give an option of extending ptcl_dic in parameters.in, or bring it up on higher level.
 * SUSYHIT file handling? Do we want to provide with a routine to break-up stop -> f fbar neutralino results?
 * We need more safety switches for pythia run. Code crashes if LHE file is not produced or pythia can not read the param card 
  11:18:26.691 ERROR    smodels.tools.xsecComputer:206 LHE events not found in pythia output
Traceback (most recent call last):
  File "./run.py", line 74, in <module>
    xsecs = xsecComputer.computeXSec(sqrts, 0, int(ioPar.nevts), slhafile)
  File "/Users/kulkarni/smodels_io_develop/smodels/smodels/tools/xsecComputer.py", line 73, in computeXSec
    loXsecs = crossSection.getXsecFromLHEFile(lheFile)
  File "/Users/kulkarni/smodels_io_develop/smodels/smodels/theory/crossSection.py", line 555, in getXsecFromLHEFile
    reader = lheReader.LheReader(lhefile)
  File "/Users/kulkarni/smodels_io_develop/smodels/smodels/theory/lheReader.py", line 42, in __init__
    self.file.seek(0)
AttributeError: 'bool' object has no attribute 'seek'
 * There are too many pythia cards. Please cleanup.
 * Put a safety switch for no slha file: 

Traceback (most recent call last):
  File "./run.py", line 50, in <module>
    slhaStatus.printout("file",args.outputfile)
  File "/Users/kulkarni/smodels_io_develop/smodels/smodels/theory/printer.py", line 41, in printout
    self.output = self.formatData()
  File "/Users/kulkarni/smodels_io_develop/smodels/smodels/tools/slhaChecks.py", line 52, in formatData
    return self.formatSLHAData()
  File "/Users/kulkarni/smodels_io_develop/smodels/smodels/theory/printer.py", line 174, in formatSLHAData
    output += "Sigmacut: " + str(addunit(self.sigmacut, "fb")) + "\n"
AttributeError: 'SlhaStatus' object has no attribute 'sigmacut'
Suchitas-MacBook-Pro:smodels kulkarni$ 
 * In many files Synopsis are missing in the doxygen strings.
 * In the database public version, do not give away the contact persons names from CMS?
 * Every database folder must have sms.root if we decide on that to be the format to give exclusion lines in. 
 * Always write info.txt in the same order of metadata.

== Done ==
 * Format XSEC block output to %16.8E from %f. (IO_ref branch modified)
