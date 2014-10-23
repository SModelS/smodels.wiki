#acl +DeveloperGroup:read,write,revert -All:write,read Default
<<ManualPage()>>

{{attachment:roadmap.png}}

== People: ==
||SuK - [[SuchitaKulkarni|Suchita]] ||UL - [[UrsulaLaa|Ursula]] ||WM [[WolfgangMagerl|Wolfi M]] ||AL - [[Andre Lessa]] ||
||WW - [[walten|Wolfgang W]] ||SK - [[SabineKraml|Sabine]] ||VM - VeronikaMagerl ||MT - MichaelTraub ||
||AlL - AlexanderLeopold || || || ||


== Fixes to be done for 1.0 ==
 * introduce an upper bound to the computation time of pythia6 [WW] (Or: move to pythia8)
 * clean up database, check it all. Make sure that all the data are public [VM,AlL] 
 * Dont ship expected upper limits in the official database version [VM]
 * Check if units are added to cross-sections in the SLHA XSEC block [SuK?]
 * Accommodate stop -> charm + neutralino results by redefining particle dictionary for jets. [AL,SuK]
 * Give an option of extending ptcl_dic in parameters.in, or bring it up on higher level. [AL?]
 * move the databaseBrowser to experiment [VM,MT]

== Validation to be done for 1.0 ==
 * finish the validation [VM, MT, AlL, UL, SuK]
 * validate new results [VM]

== Presentation issues to be done for 1.0 ==
 * FAQ and recipes [AL, SuK, UL, WW]: please write ipython notebooks, see smodels/recipes. I (WW) will transform them to html pages.
 * Write the manual [WM starts]
 * Installation / deployment [WW, WM]
 * Update wiki pages [WW]

== Safety switches to be put ==

 * ./tools/xsecComputer.py, addXSecToFile does not check if the input file is an SLHA file. cross-sections can be written to the file only if the input file is an SLHA file. There should be an error message given if the file is not SLHA file. The current check only ensures existence of some input file and assumes it is SLHA format. 
 * both slha and lhe decomposition should check if the input file exists and has the correct format, else give corresponding error message
 * xsecComputer.computeXSec is not robust for wrongly formatted input parameters, e.g. non unum sqrts, string maxorder
 * in slhaDecomposer.decompose, error if doCompress=True and minmass=-1(=default)

== Tasks for later ==
 * SUSYHIT file handling? Do we want to provide with a routine to break-up stop -> f fbar neutralino results?
  . [SuK will add the code to smodels-tools]
 * Introduce pythia8 [VM]
 * Introduce !MicroMegas as an external tool [VM, WW]
 * turn xsecComputer into a class [WW]
 * rethink mass compression
 * Make the branch ordering in Elements proper. I get Element is: {{{[[[ta+],[ta-]],[[ta+],[nu]]]}}} and Element is: {{{[[[ta+],[ta-]],[[nu],[ta+]]]}}} as two distinct elements. They are the same thing. [AL?]

== Tasks for much later ==
 * Introduce efficiency maps [AL, UL, VM]
 * Define an SLHA standard for simplified models results [Les Houches]
 * implement HCSP and educate the rest of the smodels group about it [AL]

== Done ==
 * Format the onscreen output to Exp format [UL, WW].
 * migrate IO and SLHA checker to develop branch. Check the code. [UL,SuK,WW,LA]
 * deprecate addunit, rmvunit [WW]
 * When pythia and nllfast is not compiled, the SModelS error message should include this possibility as a hint. Right now I get 
{{{ 
20:54:12.774 ERROR    smodels.tools.xsecComputer:206 LHE events not found in pythia output
Traceback (most recent call last):
  File "./run.py", line 96, in <module>
    xsecs = xsecComputer.computeXSec(sqrts, 0, int(ioPar.nevts), slhafile)
  File "/Users/kulkarni/smodels_io_ref_fixed/smodels/smodels/tools/xsecComputer.py", line 73, in computeXSec
    loXsecs = crossSection.getXsecFromLHEFile(lheFile)
  File "/Users/kulkarni/smodels_io_ref_fixed/smodels/smodels/theory/crossSection.py", line 555, in getXsecFromLHEFile
    reader = lheReader.LheReader(lhefile)
  File "/Users/kulkarni/smodels_io_ref_fixed/smodels/smodels/theory/lheReader.py", line 42, in __init__
    self.file.seek(0)
AttributeError: 'bool' object has no attribute 'seek'
Suchitas-MacBook-Pro:smodels kulkarni$ 
}}}
I would like 20:54:12.774 ERROR    smodels.tools.xsecComputer:206 LHE events not found in pythia output to say 20:54:12.774 ERROR    smodels.tools.xsecComputer:206 LHE events not found in pythia output, presumably you forgot to compile pythia. [WW]
Also, run.py should handle this error properly and not give a traceback on screen. Put traceback in logfile. 
 * [UL] In branch IO_ref: Put a safety switch for no slha file:

Traceback (most recent call last):

 . File "./run.py", line 50, in <module>
  . slhaStatus.printout("file",args.outputfile)
 File "/Users/kulkarni/smodels_io_develop/smodels/smodels/theory/printer.py", line 41, in printout
  . self.output = self.formatData()
 File "/Users/kulkarni/smodels_io_develop/smodels/smodels/tools/slhaChecks.py", line 52, in formatData
  . return self.formatSLHAData()
 File "/Users/kulkarni/smodels_io_develop/smodels/smodels/theory/printer.py", line 174, in formatSLHAData
  . output += "Sigmacut: " + str(addunit(self.sigmacut, "fb")) + "\n"

AttributeError: 'SlhaStatus' object has no attribute 'sigmacut' Suchitas-MacBook-Pro:smodels kulkarni$ [UL]
 * Turn SmsDictionary into a script [WW]
 * Turn ListOfAnalyses into a script [WW, VM]
 * make sure the smodels directory can be renamed [WW]
 * make it possible to compute LO xsecs with !MicroMegas, but compute the higher order cross sections
  . with SModelS [UL, AL]
 * Fix testSlhaChecks.py, currently the bad file test reports an error. [UL]
 * validate refactored version [SuK, AL, UL]
 * List known issues with pythia6 [WW] See KnownIssuesWithExternalTools
 * Remove dependency on pretty tables [WM,WW]
 * Format XSEC block output to %16.8E from %f. (IO_ref branch modified)
 * {{{smodels.experiment.smsInterpolation:}}} error messages should be removed. They appear only for no extrapolation type of error, which is a bit misleading. What happens to other types of errors? e.g. masses out of range?
 * There are too many pythia cards. Please cleanup.
 * smsdictionary page has no entry for T1tttt
 * fix this: {{{ lpsc4034m:smodels kulkarni$ ./tools/xsecComputer.py ./inputFiles/slha/squarks_charm.slha -k

17:21:09.982 ERROR    __main__:287 Compute SLHA cross section, print out, but do not add to file. TODO: not yet implemented. }}}

 * In the database public version, do not give away the contact persons names from CMS? (WW: Is this fixed already?) [VM]
 * Some of the old info.txt files (e.g. folder 2012 contains entries like  figures, bibtex, do we need them? Are they cleaned up in the git  version?) [VM (they are, arent they? WW) On release branch they are. (VM)]
 * Check back with the experimentalists about ATLAS-SUSY-2013-11 hepdata data [UL,SuK,SK]
  . http://hepdata.cedar.ac.uk/view/ins1286761/all;jsessionid=1jrs59e11cjse
 * We need more safety switches for pythia run. Code crashes if LHE file is not produced or pythia can not read the param card
  . 11:18:26.691 ERROR    smodels.tools.xsecComputer:206 LHE events not found in pythia output

Traceback (most recent call last):

 . File "./run.py", line 74, in <module>
  . xsecs = xsecComputer.computeXSec(sqrts, 0, int(ioPar.nevts), slhafile)
 File "/Users/kulkarni/smodels_io_develop/smodels/smodels/tools/xsecComputer.py", line 73, in computeXSec
  . loXsecs = crossSection.getXsecFromLHEFile(lheFile)
 File "/Users/kulkarni/smodels_io_develop/smodels/smodels/theory/crossSection.py", line 555, in getXsecFromLHEFile
  . reader = lheReader.LheReader(lhefile)
 File "/Users/kulkarni/smodels_io_develop/smodels/smodels/theory/lheReader.py", line 42, in __init__
  . self.file.seek(0)

AttributeError: 'bool' object has no attribute 'seek' [WW: SuK, can you please add the slha file to reproduce the error?]
 * Always write info.txt in the same order of metadata [Suchi, this should be the case, no?].
 * In many files Synopsis are missing in the doxygen strings [SuK, I just checked in develop. All python files seem to have synopses?! WW]
[SuK: we dont have exclusion lines in the public version. The public gets only upper limits in sms.py. No exclusion lines, no ROOT. WW]
 * Every database folder must have sms.root if we decide on that to be the format to give exclusion lines in
 * The format of "checked" field is different in different info.txt files, VM seems to write checked for each topology in an analysis, in the older info.txt, the field stands for all the topology in that analysis. [SuK: this is on purpose, we allow for a checking all topologies at once, and for topology-specific checks. Are you ok with this? WW]
