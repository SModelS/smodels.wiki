This page lists the publicly available codes, which are being used by SModelS at the moment. 

SModelS uses: 
 * [[http://home.thep.lu.se/~torbjorn/pythiaaux/recent.html|Pythia]] for cross-section generation at LO. The pythia cross-sections for EW-ino, sleptons are used at LO throughout the code. For colored stuff, the cross-sections are computed at NLL by NLLfast. Remember to use a consistant mass spectrum and BR ratios in SLHA file to test pythia output. 
 * [[http://web.physik.rwth-aachen.de/service/wiki/bin/view/Kraemer/SquarksandGluinos|NLLFast]] for NLL cross-sections for squarks and gluinos. K-factors at NLO and NLL are used in order to rescale the LO cross-section obtained by pythia. Remember, NLLfast does not flavor dependent give cross-sections for the first two generation particles, hence the K-factors need to be used. This code does not need any BR ratios. The grids are obtained for cteq and mstw pdf's with the help of prospino. Version 1.2 gives cross-sections at 7TeV and version 2.1 is for 8TeV. 

Various checks on the code are being done. A list of checks done can be found below: 
 * a DecompositionChecks page to list comparisons with Walkding
 * a [[NllChecks|NLLcs Checks]] page to list comparisons of NLLcs implementation

BugReports
