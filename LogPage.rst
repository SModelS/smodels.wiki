#acl +DeveloperGroup:read,write,revert -All:write,read Default
<<LockedPage()>>

== People: ==
 * SuK - Suchita (theory)
 * AL - Andre (theory)
 * SK - Sabine (theory)
 * UND - Ursula und Doris (experiment)
 * WW - Wolfgang (experiment)

== Code Log: ==

=== 07-16-2013 ===
 * New classes introduced in !CrossSection.py to store cross-section information (SingleXSecInfo and XSecInfoList). Replaces old CMdic dictionary.
 * Major changes in XSecComputer.compute:
   * '''donlo has been removed. Now the cross-section order information is passed through !XsecsInfo or !CrossSection.XSectionInfo (see below)'''
   * Now the sqrts values and the order of the cross-sections to be computed are no longer hard-coded. They can be selected by !XsecsInfo or !CrossSection.XSectionInfo. Any list of cross-sections can be chosen. However for now we just have NLO and NLL k-factors for 7 and 8 TeV. If no cross-section information is found, default values will be used and a warning message will be printed
   * There is an additional option to generate random (tempfile) LHE file names: tmpfiles (default=False -> fort_xx.68 format is used)
   * '''Instead of returning the CMdic dictionary with cross-section information, now a XSecInfoList object is returned with key !XsecList'''
 * Major changes in how the cross-section information is generated and stored:
   * The cross-sections to be computed/analysed can be defined in the main file using !CrossSection.XSecInfoList('string listing the cross-sections') and storing the result in !CrossSection.XSectionInfo. If not defined, whenever this information is required, it will be generated with default values and a warning message will be printed.
   * The !CrossSection.XSectionInfo object is used by:
       * XSecComputer.compute to decide which cross-sections to compute
       * SLHATools.writeXSecToSLHAFile to decide which cross-sections to compute and write to file
       * SLHADecomposer.decompose to select which cross-sections to get from SLHA file (''ONLY if reading cross-sections from file'')
       * SMSAnalysis.generateElements to decide which labels refer to the sqrts value of the analysis and generate the appropriate !WeightFormat dictionary

=== 07-12-2013 ===
 * SLHATools.uniqueName gives a unique identifier to an SLHA file, based on the parameters

=== 07-11-2013 ===
 * Important structural changes. Should have minimal effect on the end-user, except for:
    * '''Now XSecComputer.compute MUST BE called before SMSAnalysisxx.load()!!'''
    * The output in !ListOfAnalysis has been modified. Now the elements in each analysis are simpler structures containing a !MassWeightList and a particle string (more below).
       I have adapted SMSmain to properly print the output
 * ''There have been no changes in the final result structure (Analysis.!ResultList)''
 * The main changes include:
    * Added 2 new topology classes: ATop (to hold analysis topologies) and CTop (to hold cluster topologies)
    * Each new topology now holds a list of elements and have different addElement methods. Now GTop is more economical and the relevant methods haven been moved to the new topologies
    * ATop holds analysis elements (AElement), each one containing just the particle list in string format and a list of "!MassWeight" objects. !MassWeight objects just hold a mass array and its respective weight. This way all the clumsiness of nested mass arrays and nested weights in EElements (inside EAnalysis.Top.!ElList) has been avoided
    * CTop hols cluster elements (CElement), which are even simpler: just contain the particle list in string format and the respective weight. At this level the element no longer holds information about its mass, since all elements in the same CTop must contain the same mass, which is now stored in CTop.clustermass
 * clusterTopology has become obsolete. Now to generate a CTop object from a ATop object one can simply call CTop(ATop,masscluster)
 * evaluateCluster now belongs to CTop



=== 07-09-2013 ===
 * SLHAdecomposer can now deal with xsec information
 * SLHATools has now the method writeXSectionToSLHAFile to add xsec information to SLHA file

=== 06-27-2013 ===
 * introduced caching in SMSResults

=== 06-16-2013 ===
 * !FeynmanGraphs.draw now catches import errors: if pyfeyn is not installed, then .draw will simply do nothing.

=== 06-13-2013 ===
 * Introduced an output class to store the theoretical prediction and the corresponding upper limit for a given cluster in a given analysis.
 * Introduced !ResultList in EAnalysis to store all the information about the theoretical predictions for the analysis and the corresponding experimental upper limit
 * The old ouput format can be restored by using !ClusterOutput.oldformat(). '''See example in the new version of SMSmain.py'''
     Even with oldformat there has been a small change in the conditions output, to make it more standard. Now it always returns a dictionary with a list of conditions for each weight

=== 06-12-2013 ===
 * All EAnalysis objects should contain a simple result/plot entry (one constraint and one plot). This is already taken care by Factory and by the split() function in SMSAnalysisList.py
 * Moved !MassDist to EAnalysis object (no more need to use !ClusterTools.!DistAnalyses), since now each EAnalysis object just contains one plot
 * Cleaned up !GetPlotLimit and simplified the output. Now it only returns a single value = the plot limit for the input mass (Before it returned a list with several limits, one for each plot in EAnalysis. But since now EAnalysis corresponds to a simple plot, the old output has become redundant). '''This required a small change in the SMSmain.py file''' ''(sigmalimit = [Analysis.plots.values()[0][1][0],sigmalimit])''
 

=== 06-11-2013 ===
 * factorized XSecComputer (WW)
 * !ParticleNames.ptype -> !ParticleNames.getName (WW)

=== 06-06-2013 ===
 * .smodelsrc mechanism introduced, see example in etc/smodelsrc (WW)

=== 06-03-2013 ===
 * XSecPrediction -> ReferenceXSec
 * !TheoryPrediction introduced to allow for a simpler way to access the reference cross section
 * SMSAnalyses -> SMSAnalysisList
 * SMSDataObjects.EAnalysis -> SMSAnalysis.SMSAnalysis
 * SMScompAna.py -> compareAnalysisListWithFactory

=== 05-31-2013 ===
 * SMSgetlimit -> !LimitGetter

=== 05-28-2013 ===
 * added !RefXsecCalculator to bin/ (UND)
 * added test/runRecreate, to produce plots that compare original and reproduced exclusion lines (UND)
 * removed SMSResults.!ResultsForSqrts, use SMSResults.considerRuns instead. (UND)
 * made strtoel obsolete, since one can always produce an EElement, or a BElement, and ask for the particles.
 * implemented == operators for EElement, GTop, BElement. They call .isEqual with default arguments. 
 * made SMSmethods obsolete
 * introduced !TopologyList that knows how to add topologies
 * split up SMSDecomp into LHEDecomposer and SLHADecomposer
 * cleanup, cleanup, cleanup, cleanup, cleanup
 * in SMSXSecs and NLLXSecs moved to absolulte paths, plus added some exception safety
 * started a plots/ directory
 * SMSXSec moved to XSecComputer. Can now also do sandboxing, for parallelization (or use with the web)
 * XSecComputer now returns a !CrossSection object which behaves much like a dictionary, plus it has some convenience methods.

=== 05-27-2013 ===
 * added GTop.checkConsistency which makes sure that all elements comply with the overall topology.(WW)
 * BElement and EElement now return their canonical SModelS description when cast to a string (e.g. via a 'print element' statement)
 * Rodd, Reven, !PtDic, ptype, !SimParticles moved to !ParticleNames.py
 * !AddToAnalysis has moved to EAnalysis, as "add".
 * Introduced !ClusterTools that holds all code used for computing mass averages, and performing clustering.
 * Eval_cluster has become GTop.evaluateCluster
 * !EvalRes has become EAnalysis.evaluateResult. Then there is also EAnalysis.evaluateResults
 * split up eltostr and strtoel. eltostr is obsolete, the __str__() members of BElement, EElement, etc take care of this.
 * can construct EElement and BElement from strings now. Will make strtoel obsolete 
 * Moved remaining global variables from SMSglobals to !ClusterTools
 * moved Ceval et al. to !AuxiliaryFunctions
 * moved GTop to SMSDataObjects

=== 05-24-2013 ===
 * abandoned 'tools/'. All executables moved from 'tools/' to 'bin/', 
   all other auxiliary code resides now in 'Tools/' (WW).
 * dropped 'regression/', moved the exectuables to 'test/', the LHE files to 'lhe/'.
 * updated the drawing routines, 'asciiDraw.py -h' and 'feynDraw.py -h' work now.
 * added test/run_all.py, this runs all executables found in 'bin/', and checks if the return statuses are
   zero. Helps when refactoring code, it's an easy way to check if the code base is broken.
 * starting to break up SMSmethods. The getEventTop routine went into !TopologyBuilder. 
   The !TopologyBuilder is meant to contain all the code that is needed to create a SModelS description of an SMSEvent.
   Some of the compression code still resides in SMSmethods, it should slowly move to !TopologyBuilder.
   I also started to introduce an SMSDataObjects unit, that is meant to contain "data classes", e.g. EAnalysis, GTop, EElement, and all of those structures needed for SModelS descriptions of events. I started with EAnalysis, now the rest is meant to follow, but possibly avoiding cyclic dependencies (SMSDataObjects depending on SMSmethods which depends on SMSDataObjects)
 * added Tools for auxiliary code that cannot be attributed to either Experiment or Theory or Test or ...
 * moved Experiment.SMSUnits to Tools.!PhysicsUnits


=== 05-23-2013 ===
 * MParticle -> Particle (AL)
 * Replaced getNextEvent and getMom by LHEReader (AL)
 * svn clean up (AL,WW)
 * moved all slha files to a single directory: slha/ (WW)
 * the functions addunit and rmvunit now live in SMSUnits, not in SMSHelpers (WW)
 * Created a module called Experiment. It's intended to contain all code that is connected with the experimental results and their retrieval from the database. SMSUnits, SMSResults plus helper classes moved there (WW)
 * Created a module called Theory. It contains Suchi's cross section calculation code (WW)
 * Introduced a series of Tools units: !ROOTTools, for code that meddles with ROOT objects, SLHATools, for code that deals with SLHA files. (WW)
 * Created function createSLHAFile in SLHATools (UND)
 * Created function getTGraphfromContour in ROOTTools (UND)

=== 05-22-2013 ===
 * added LHEReader
 * Cleaned up SMSglobals
 * Switched to 2-space indentation in several (but not all) SMS*.py files
 * Slightly modified output for numerical conditions. If the values to be compared are both zero, returns 'N/A' (in the old True/False evaluation it would return False)
 * Included mass and invisible compression for SLHA decomposition
   * The !DoCompress, !DoInvisible and minmassgap variables should now be passed through LHEDecomp or SLHADecomp.
 * Split analyses in 7 and 8 TeV blocks (in SMSanalyses.py)
 * Implemented proper theoretical value comparison according to the analysis center of mass energy:
   * If SMSglobals.CMdic (see below) and the Analysis.sqrts have been defined, only the proper sigma*BR values are kept for the corresponding analysis. For instance, if Analysis.sqrts = 7 TeV, only the sigma*BR values at 7 TeV are used
   * If either Analysis.sqrts = 0 (default) or CMdic is empty (default), all the values are used, which gives the old output
   * Included a dictionary (CMdic) for the weights/cross-sections in the SMSxsec output to define the sqrts value of the weights ('7 TeV (NLO)' = 7 [TeV],...). The dictionary is stored in SMSglobals (I know, I know) and called by !AddToAnalysis to get the sqrts values for the theoretical predictions. I couldn't find a better way to pass this information, except actually looking for the "7TeV" and "8TeV" strings in the weight keys. But I think the latter is less general and more dangerous.
   * Included the sqrts value for all analyses. Luckily this has already been defined in the Factory, so no changes are needed there.


=== 05-21-2013 ===
 * Included SMSResults.getSmartUpperLimit in SMSgetlimit, instead of the interpolation there. (UND)
 * Function recreateHist in regression/testGetLimit.py to fill a histogram with the results from SMSgetlimit. (UND)

=== 05-18-2013 ===
 * Introduced numerical evaluation of conditions. 
    * Two convenient functions were introduced (Csim and Cgtr) which can be used to compare elements (see examples in new SMSanalyses file). ''If these functions are used, the conditions must be separated by ";" instead of ",".''
    * The new version should be backward compatible
 * Removed units from SMSResults.getInterpolatedUpperLimit and SMSgetlimit
 * Updated SMSanalyses to new notation
 * Small fix for the case of negative masses

=== 05-17-2013 ===
 * Updated SMSanalyses (check comments on ListOfAnalyses)
 * Modified analyses.load() function. Now it returns the !ListOfAnalyses and no longer stores results in SMSglobals. This way the user can more easily choose which !ListOfAnalyses to use (from Factory or from SMSanalyses.py). I have modified SMSmain.py accordingly
 * Included a very rough analysis comparison routine (SMScompAna) to check differences between Factory and SMSanalyses.py. It is not "smart" and only compares strings. But at least checks which analyses are missing or ''might'' differ
 * Fixed small bugs in !SimParticles


=== 05-14-2013 ===
 * Updated code structure:
    * Removed DBranch class
    * Now there are 2 element classes: BElement = "1-branch element" (old TElement) and EElement = "event element" (holds 2 or more branches)
    * Now global topologies (GTop) hold a list of EElements and the number of vertices and particle insertions (as a nested list)
    * To avoid confusion, EElement has 2 (or more) branches in EElement.B. Each element in EElement.B is a TElement (1-branch element)
    * I have updated the SMSanalyses.py file accordingly, but '''SMSAnalysisFactory also needs to be updated'''
    * I tried to make the code flexible for any number of branches (for future generalization), but it was not always simple, so for now the number of branches is assumed to be two. 
 * New method (SMSInterpolation) for looking up experimental results from histograms, to account for various
  . intermediate mass information. See [[attachment:MI.pdf]] (UND).

=== 04-25-2013 ===
 * Implemented topology compression for the case of compressed spectrum and "effective LSPs".
  . The mass compression can be turned on/off by the "DoCompress" variable in SMSglobals.py. Two masses are considered compressed if abs(mass1-mass2) < SMSglobals.minmassgap. The effective LSP compression (nu + LSP = LSP') can be turned on/off by the "DoInvisible" variable in SMSglobals.py. If DoCompress = True and DoInvisible = True, both compressions will be repeateadly applied  to all topologies until no more compressions are possible. To avoid double counting events later, only distinct topologies are kept.
 * made Tx name lookups insensitive to the case of w's and z's, i.e. T6bbww and T6bbWW are treated alike.
  . Introduce the uppercase W's and Z's as the "canonical" names. (WW)

=== 04-24-2013 ===
 * Implemented mass combination according to distance in experimental limit space (AL)
  . Now only masses which fall in the histogram range are considered (output is considerably shorter now)
  The mass distance is defined in MassDist as the relative change in the experimental upper limit for two masses The criterium for considering masses similiar is given by Analysis.masscomp (default = 0.2 = 20% variation in upper limit)
 * Modified weight combination to avoid double counting (AL)
 * Introduced an overlapping cluster algorithm in DoCluster  (AL)
 * added dictionary for the ATLAS results that are not ordered in grids (WW)
 * added interpolations for retrieving upper limits (WW)

=== 04-16-2013 ===
 * Fully implemented units. It can be turned on/off by "useUnits" in SMSHelpers (AL)
 * Included getBin functions in main code (AL)
 * Implemented linking to SuK NLO code (it can be turned on/off with "donlo" in SMSmain. If donlo = False, there is no need to install NLLfast)
 * Fixed small bug in SMSResults.getx
 * Partially implemented new mass combination procedure (turned on/off by "uselimits" in EvalRes input). Still needs to be fixed!

=== 04-12-2013 ===
 * SMSResults: getLowX,getLowY,getBinWidthX,getBinwidthY,exists added (WW)
 * added units in SMSResults. Can be turned on via SMSResults.useUnits(). Needs Unum, see svn. (WW)

=== 04-11-2013 ===
 * Added a simple SMSResults.getComment (WW)

=== 04-09-2013 ===
 * Included interpolation in !GetPlotLimit (UND,AL)

=== 04-09-2013 ===
 * '''Renamed the function !EqualParticles to !SimParticles''' (AL)
 * Updated SMSmethods.py, SMSanalyses.py and SMSgetlimit.py to comply with the "extended bracket" notation. From now on the old notation (flat list of particles) is obsolete. (AL)

=== 04-06-2013 ===
 * '''Renamed the variable Analysis.plotpath to Analysis.run'''. It should be set to the run type. If not defined, run will be set to "None" and the latest one will be used (affects SMSanalyses.py and SMSgetlimit.py) (AL)
 * Updated output format in SMSmain.py to prettytable (AL)
 * Added function !BinMass(massarray,binpars), which replaces a massarray by its binned values, according to the bin parameters set in binpars (binpars = [binwidthX,binwidthY,xmin,ymin]) (AL)
  . (the binning of intermediate masses (not mother or LSP) are done using the bin parameters for X)
 * Added !GetPlots method for Class !EAnalysis. It checks if the histograms defined in Analysis.plots exist and saves the bin parameters in Analysis.masscomp to be used when combining masses. If there are several analyses for one result entry, the minimum bin width (and xmin,ymin) are kept
 * Implemented the "theory histogram" method for combining masses. It is implemented by the !EvalRes function: (AL)
  1. For a specific result (entry in Analysis.result), all the elements in Analysis have their masses replaced by binned masses according to the bin parameters stored in Analysis.masscomp[result]
  1. The weight for all identical masses are then combined
  1. The result and conditions are then evaluated for each mass array using the combined weights
  1. The output is now a list of dictionaries with entries 'mass', 'result' and 'conditions', containing the binned massarray and the theoretical values for the result and conditions
 * Removed function !EqualMasses (for safety). It should no longer be used for comparing masses, since we are using the binned method now (AL)

=== 04-05-2013 ===
 * Added a new function to SMSResults (getx('analysis')) which returns a dict {Tx: [x1, x2,...]} with all available x values for one intermediate sparticle. (UND)
 * SMSResults: added methods: getJournal, getBibtex, getFigures, getSqrts, getConditions, getCheckedBy, getRequirement. (WW)

=== 04-03-2013 ===
 * Included a new file (SMSgetlimit.py) with a function to get the experimental results from the histogram files. Right now it can only access the "2012" limits, but it can be easily generalized later. It does assume that all root files follow a '''SPECIFIC STRUCTURE''' (all are named sms.root and the histogram names are "limit_Txxx") (AL)
 * Included a new entry in SMSanalyses.py (T2-type) which has the histogram information in the format needed by the !GetPlotLimit function (AL)
 * Slightly modified the SMSmain.py file, to call the new !GetPlotLimit function (AL)
 * Tried to include a bit more of information in the SMSmain output and make it more human-readable (AL)

=== 3-26-2013 ===
 * Renamed branch variable: vertins -> vertparts ("vertex particles") (AL)

 * Increased number of vertices by 1 (to include the LSP stable vertex) and number of entries in verparts by 1 (now it ends with 0, for LSP) (AL)

 * Weight was changed from array to dictionary with entries "7 TeV" and "8 TeV" (any number of entries/keys may be added by the user) (AL)

 * Modified the Equalxx methods (AL)

 * Added the masscomp variable to EAnalysis to be used when combining elements with similar masses at the matching procedure (AL)

 * Changed .constraints to .results in the EAnalysis class (AL)

 * Modified matching procedure. Now in 3 steps (AL):
  0. When reading the events and generate the topology list -> only combine weights for elements with identical particles and masses (identical means =, while similar means ~)
  0. Add all elements generated during events to the analysis elements (from Analysis.results) -> only combine weights with particles matching the Analysis element and identical masses
  0. Get all masses appearing in all elements of a single Analysis and generate a dictionary for equivalent masses, using the analysis-dependent mass comparison. The dictionary groups all equivalent masses and replace them by their averaged mass (with options for standard mean or harmonic mean). The grouping still is sensitive to the order in which equivalent masses appear! But each mass only "belongs" to a single group (which one is order dependent)
  0. Using the dictionary, the mass entries in each element of the Analysis are combined if they belong to the same averaged mass group. As a result a common mass list (using the averaged masses) is generated for all elements.

 * Included Suchita's cross-section code at LO (added SMSxsec.py file) (AL)
