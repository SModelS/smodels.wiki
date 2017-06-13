#acl +DeveloperGroup:read,write,revert -All:write,read Default
<<LockedPage()>>
= Bug Reports =
This page will keep track of bugs found in the code while testing. The bug found should be described or the screen output should be pasted along with the options in SMSGlobal.py file, like !DoCompress or !DoInvisible turned on or not. If possible the questions can be directed to specific person/team. Do not forget to attach the slha file used when the bug was found.

= New Reports v1.1 =

'''Bug:''' theory prediction (clustering) crashes <<BR>>
'''Crash report:''' [[attachment:smodels-20160511104614235733.crash]]<<BR>>
'''FIXED'''

{{{
Now testing /data2/theo/uschi/atlas_pmssm/Bino_forSModelS_corrected/157341191.slha
Traceback (most recent call last):
  File "./runSModelS.py", line 279, in <module>
    main(args.filename, args.parameterFile, args.outputDir)
  File "./runSModelS.py", line 195, in main
    theorypredictions = theoryPredictionsFor(expResult, smstoplist)
  File "/theo/uschi/smodelsDevelop/smodels/smodels/theory/theoryPrediction.py", line 119, in theoryPredictionsFor
    predList = _getDataSetPredictions(dataset,smsTopList,maxMassDist)
  File "/theo/uschi/smodelsDevelop/smodels/smodels/theory/theoryPrediction.py", line 203, in _getDataSetPredictions
    clusters = _combineElements(elements, dataset, maxDist=maxMassDist)
  File "/theo/uschi/smodelsDevelop/smodels/smodels/theory/theoryPrediction.py", line 279, in _combineElements
    txnameClusters = clusterTools.clusterElements(txnameEls, maxDist)
  File "/theo/uschi/smodelsDevelop/smodels/smodels/theory/clusterTools.py", line 321, in clusterElements
    clusters = _doCluster(elements, txdata, maxDist)
  File "/theo/uschi/smodelsDevelop/smodels/smodels/theory/clusterTools.py", line 360, in _doCluster
    indexCluster = IndexCluster(massMap, posMap, weightMap, set(indices),txdata)
  File "/theo/uschi/smodelsDevelop/smodels/smodels/theory/clusterTools.py", line 164, in __init__
    self.avgPosition = self._getAvgPosition()
  File "/theo/uschi/smodelsDevelop/smodels/smodels/theory/clusterTools.py", line 250, in _getAvgPosition
    avgPos = self.txdata.getValueFor(clusterMass)/fb
  File "/theo/uschi/smodelsDevelop/smodels//Unum-4.1.3-py2.7.egg/unum/__init__.py", line 411, in __rdiv__
    return Unum.coerceToUnum(other).__div__(self)
  File "/theo/uschi/smodelsDevelop/smodels//Unum-4.1.3-py2.7.egg/unum/__init__.py", line 322, in __div__
    return Unum(unit, self._value / other._value)
TypeError: unsupported operand type(s) for /: 'NoneType' and 'int'
}}}



'''Bug:''' theory prediction crashes <<BR>>
'''Crash report:''' [[attachment:smodels-20160509184147370227.crash]]<<BR>>
'''FIXED'''

{{{
Traceback (most recent call last):
  File "./runSModelS.py", line 276, in <module>
    main(args.filename, args.parameterFile, args.outputDir)
  File "./runSModelS.py", line 192, in main
    theorypredictions = theoryPredictionsFor(expResult, smstoplist)
  File "/theo/uschi/smodelsDevelop/smodels/smodels/theory/theoryPrediction.py", line 118, in theoryPredictionsFor
    predList = _getDataSetPredictions(dataset,smsTopList,maxMassDist)
  File "/theo/uschi/smodelsDevelop/smodels/smodels/theory/theoryPrediction.py", line 210, in _getDataSetPredictions
    theoryPrediction.conditions = _evalConditions(cluster)
  File "/theo/uschi/smodelsDevelop/smodels/smodels/theory/theoryPrediction.py", line 336, in _evalConditions
    exprvalue = _evalExpression(cond,cluster)
  File "/theo/uschi/smodelsDevelop/smodels/smodels/theory/theoryPrediction.py", line 384, in _evalExpression
    exprvalue = eval(expr)
  File "<string>", line 1, in <module>
  File "/theo/uschi/smodelsDevelop/smodels/smodels/theory/crossSection.py", line 229, in __rmul__
    return self * other
  File "/theo/uschi/smodelsDevelop/smodels/smodels/theory/crossSection.py", line 224, in __mul__
    newList[ixsec] = xsec * other
  File "/theo/uschi/smodelsDevelop/smodels/smodels/theory/crossSection.py", line 103, in __mul__
    raise SModelSError()
SModelSTheoryError: None
}}}


= Open Issues =

'''Bug:''' Inconsistant output for the analysis ATLAS_CONF_2013_028:TChiChipmStauL <<BR>> '''Anchor:''' ATLAS2013028Bug <<Anchor(ATLAS2013028Bug)>><<BR>> '''Submitted by:''' Suchi <<BR>> '''For:''' Andre, WW <<BR>> '''Input_file:''' [[attachment:ATLAS_CONF_2013_028_bug.slha]] <<BR>> '''Number of events:''' 10k <<BR>> '''SMSGlobals options:''' Defaults <<BR>>

'''Screen output:'''

{{{
---------------Analysis Label =  ATLAS_CONF_2013_028:TChiChipmStauL
GetPlotLimit: Number of intermediate masses do not match histogram
GetPlotLimit: Number of intermediate masses do not match histogram
GetPlotLimit: Number of intermediate masses do not match histogram
GetPlotLimit: Number of intermediate masses do not match histogram
}}}
'''Machines tried:''' Both Suchi's mac machine and SModelS <<BR>> '''Resolved:''' Maybe?    '''Date resolved:'''   <<BR>> '''Solution:'''  '''Suggestion:''' check info.txt for this analysis, it should have something like, x: TChiChipmStauStauL: 050, TChipChimSlepSnu: 050, TChiChipmStauL: 050 (UnD/WW can you confirm?) <<BR>> WW: I cannot reproduce the bug, can you try with the svn head to see if the problem still exists?

----------
= Closed Reports =
'''Bug:''' !DoCluster can decide to stop the clustering procedure when the cluster list is too large. SMSAnalysis.evaluateResults doesnt deal with the situation though, see line 191 <<BR>> '''Anchor:''' !ClusterBug <<Anchor(ClusterBug)>> <<BR>> '''Submitted by:''' WW <<BR>> '''For:''' Andre<<BR>> '''Input_file:''' FIXME will have to write the rest of the bug report later <<BR>> '''Number of events:''' <<BR>> '''SMSGlobals options:'''<<BR>>

'''Machines tried:''' <<BR>> '''Resolved:''' Yes '''Date resolved:''' 6-11-2013 '''Solution:''' Use unclustered (individual) masses, if clustering fails '''Suggestion:''' <<BR>>

-----------

'''Bug:''' Event decomposition does not work, Unum bug? <<BR>> '''Anchor:''' !UnumBug <<Anchor(UnumBug)>> <<BR>> '''Submitted by:''' Suchi <<BR>> '''For:''' Andre, WW <<BR>> '''Input_file:''' T1.slha <<BR>> '''Number of events:''' 50 K<<BR>> '''SMSGlobals options:''' Defaults specific analysis selected by command <<BR>> Tx = "T1" ana=["alphaT", "alphaT8TeV"]

!ListOfAnalyses = SMSAnalysisFactory.load( anas=ana, topos=Tx) <<BR>>

'''Screen output:'''

{{{
gluinos decoupling limit 7 TeV
Xsec   {'7 TeV (LO)': {(1000021, 1000021): 2.34E-02 [fb], (1000022, 1000022): 1.77E-01 [fb]}, '8 TeV (LO)': {(1000021, 1000021): 4.03E-02 [fb], (1000022, 1000022): 1.60E-01 [fb]}, '7 TeV (NLL)': {(1000021, 1000021): 5.31E-02 [fb], (1000022, 1000022): 1.77E-01 [fb]}, '8 TeV (NLL)': {(1000021, 1000021): 8.76E-02 [fb], (1000022, 1000022): 1.60E-01 [fb]}}
Traceback (most recent call last):
  File "./SMSmain.py", line 58, in <module>
    SMSTopList = LHEDecomposer.decompose(lhefile,W,nevts,DoCompress,DoInvisible,minmassgap)
  File "/Users/kulkarni/SMSDecomposition/Theory/LHEDecomposer.py", line 37, in decompose
    SMSTopListEv = TopologyBuilder.fromEvent(Event, weight, doCompress, doInvisible, minmassgap)
  File "/Users/kulkarni/SMSDecomposition/Theory/TopologyBuilder.py", line 33, in fromEvent
    if DoCompress and minmassgap==None:
  File "build/bdist.macosx-10.7-intel/egg/unum/__init__.py", line 352, in __cmp__

  File "build/bdist.macosx-10.7-intel/egg/unum/__init__.py", line 269, in matchUnits
}}}
'''Machines tried:'''  Suchi's mac <<BR>> '''Resolved:''' Maybe?   '''Date resolved:'''   <<BR>> '''Solution:'''  '''Suggestion/observation:''' SLHA based decomposition seems to go through, although does not give any results for T1 in alphaT analysis. (WW: maybe this is fixed, plus we know that for massless neutralinos we run into problems?)  <<BR>>

----------
'''Bug:''' TChipmSnuSlep.slha does not go through the decomposition with SMSmain.py <<BR>> '''Submitted by:''' Suchi <<BR>> '''For:''' WW <<BR>> '''Input_file:''' /slha/ TChipmSnuSlep.slha<<BR>> '''Number of events:''' 10k <<BR>> '''SMSGlobals options:''' Defaults <<BR>>

'''Screen output:'''

{{{
Traceback (most recent call last):
  File "./SMSmain.py", line 89, in <module>
    Analysis.add(SMSTopList)
  File "/Users/kulkarni/SMSDecomposition/Theory/SMSAnalysis.py", line 126, in add
    if sqrts.asNumber() and len(CMdic) > 0:
AttributeError: 'NoneType' object has no attribute 'asNumber'
}}}
'''Machines tried:''' Suchi's mac machine  <<BR>> '''Resolved:''' Yes    '''Date resolved:'''   <<BR>> '''Solution:'''

----------
'''Bug:''' SMSAnalysisFactory does not work <<BR>> '''Submitted by:''' Suchi <<BR>> '''For:''' WW <<BR>> '''Input_file:''' [[attachment:DESY_stop.slha]] <<BR>> '''Number of events:''' 10k <<BR>> '''SMSGlobals options:''' Defaults <<BR>>

'''Screen output:'''

{{{
Suchitas-MacBook-Pro:SMSDecomposition kulkarni$ ./SMSmain.py
running pythia
try to run pythia_lhe at sqrt(s)=8 with 10000 events
done running
running pythia
try to run pythia_lhe at sqrt(s)=7 with 10000 events
done running
Number of Global topologies =  12
+----------+-----------+------------------------+-----------+--------------------------------+
| Topology | #Vertices |      #Insertions       | #Elements |         Sum of weights         |
+----------+-----------+------------------------+-----------+--------------------------------+
|    0     |   [2, 2]  |    [[2, 0], [2, 0]]    |     50    | {'7 TeV (LO)': 3.12E+01 [fb],  |
|          |           |                        |           |  '7 TeV (NLO)': 3.12E+01 [fb], |
|          |           |                        |           |  '8 TeV (LO)': 4.24E+01 [fb],  |
|          |           |                        |           |  '8 TeV (NLO)': 4.24E+01 [fb]} |
|    1     |   [1, 1]  |       [[0], [0]]       |     1     | {'7 TeV (LO)': 6.35E+01 [fb],  |
|          |           |                        |           |  '7 TeV (NLO)': 6.35E+01 [fb], |
|          |           |                        |           |  '8 TeV (LO)': 8.63E+01 [fb],  |
|          |           |                        |           |  '8 TeV (NLO)': 8.63E+01 [fb]} |
|    2     |   [1, 2]  |     [[0], [2, 0]]      |     19    | {'7 TeV (LO)': 3.60E+01 [fb],  |
|          |           |                        |           |  '7 TeV (NLO)': 3.60E+01 [fb], |
|          |           |                        |           |  '8 TeV (LO)': 4.89E+01 [fb],  |
|          |           |                        |           |  '8 TeV (NLO)': 4.89E+01 [fb]} |
|    3     |   [1, 2]  |     [[0], [1, 0]]      |     1     | {'7 TeV (LO)': 2.62E-01 [fb],  |
|          |           |                        |           |  '7 TeV (NLO)': 2.62E-01 [fb], |
|          |           |                        |           |  '8 TeV (LO)': 3.49E-01 [fb],  |
|          |           |                        |           |  '8 TeV (NLO)': 3.49E-01 [fb]} |
|    4     |   [1, 3]  |    [[0], [2, 2, 0]]    |     1     | {'7 TeV (LO)': 1.79E-01 [fb],  |
|          |           |                        |           |  '7 TeV (NLO)': 1.79E-01 [fb], |
|          |           |                        |           |  '8 TeV (LO)': 2.38E-01 [fb],  |
|          |           |                        |           |  '8 TeV (NLO)': 2.38E-01 [fb]} |
|    5     |   [2, 2]  |    [[2, 0], [1, 0]]    |     6     | {'7 TeV (LO)': 5.10E-01 [fb],  |
|          |           |                        |           |  '7 TeV (NLO)': 5.10E-01 [fb], |
|          |           |                        |           |  '8 TeV (LO)': 6.88E-01 [fb],  |
|          |           |                        |           |  '8 TeV (NLO)': 6.88E-01 [fb]} |
|    6     |   [2, 2]  |    [[1, 0], [1, 0]]    |     4     | {'7 TeV (LO)': 3.53E+00 [fb],  |
|          |           |                        |           |  '7 TeV (NLO)': 7.12E+00 [fb], |
|          |           |                        |           |  '8 TeV (LO)': 7.04E+00 [fb],  |
|          |           |                        |           |  '8 TeV (NLO)': 1.34E+01 [fb]} |
|    7     |   [2, 3]  |  [[1, 0], [1, 2, 0]]   |     24    | {'7 TeV (LO)': 1.50E+00 [fb],  |
|          |           |                        |           |  '7 TeV (NLO)': 3.03E+00 [fb], |
|          |           |                        |           |  '8 TeV (LO)': 2.99E+00 [fb],  |
|          |           |                        |           |  '8 TeV (NLO)': 5.72E+00 [fb]} |
|    8     |   [2, 3]  |  [[1, 0], [1, 1, 0]]   |     2     | {'7 TeV (LO)': 9.16E-03 [fb],  |
|          |           |                        |           |  '7 TeV (NLO)': 1.85E-02 [fb], |
|          |           |                        |           |  '8 TeV (LO)': 1.82E-02 [fb],  |
|          |           |                        |           |  '8 TeV (NLO)': 3.49E-02 [fb]} |
|    9     |   [3, 3]  | [[1, 2, 0], [1, 2, 0]] |     36    | {'7 TeV (LO)': 2.01E+00 [fb],  |
|          |           |                        |           |  '7 TeV (NLO)': 4.04E+00 [fb], |
|          |           |                        |           |  '8 TeV (LO)': 4.00E+00 [fb],  |
|          |           |                        |           |  '8 TeV (NLO)': 7.64E+00 [fb]} |
|    10    |   [3, 3]  | [[1, 2, 0], [1, 1, 0]] |     2     | {'7 TeV (LO)': 1.60E-02 [fb],  |
|          |           |                        |           |  '7 TeV (NLO)': 3.22E-02 [fb], |
|          |           |                        |           |  '8 TeV (LO)': 3.18E-02 [fb],  |
|          |           |                        |           |  '8 TeV (NLO)': 6.09E-02 [fb]} |
|    11    |   [3, 2]  |  [[2, 2, 0], [2, 0]]   |     1     | {'7 TeV (LO)': 1.88E-01 [fb],  |
|          |           |                        |           |  '7 TeV (NLO)': 1.88E-01 [fb], |
|          |           |                        |           |  '8 TeV (LO)': 2.47E-01 [fb],  |
|          |           |                        |           |  '8 TeV (NLO)': 2.47E-01 [fb]} |
+----------+-----------+------------------------+-----------+--------------------------------+
Total Number of Elements =  147
Total weight =  {'7 TeV (LO)': 1.39E+02 [fb], '8 TeV (LO)': 1.93E+02 [fb], '7 TeV (NLO)': 1.46E+02 [fb], '8 TeV (NLO)': 2.06E+02 [fb]}




Traceback (most recent call last):
  File "./SMSmain.py", line 87, in <module>
    SMSmethods.AddToAnalysis(SMSTopList,Analysis)
  File "/Users/kulkarni/SMSDecomposition/SMSmethods.py", line 734, in AddToAnalysis
    if sqrts.asNumber() and len(CMdic) > 0:
AttributeError: 'NoneType' object has no attribute 'asNumber'
}}}
'''Machines tried:''' Both Suchi's mac machine and SModelS <<BR>> '''Resolved:''' Yes    '''Date resolved:'''   <<BR>> '''Solution:'''

----------
'''Bug:''' SimEls and EqualEls has problems with order = False option <<BR>> '''Submitted by:''' Suchi <<BR>> '''For:''' Andre <<BR>> '''Input_file:''' [[attachment:DESY_stop.slha]] <<BR>> '''Code_file:''' [[attachment:SimElms.py]] <<BR>> '''Number of events:''' 10k <<BR>> '''SMSGlobals options:''' Defaults <<BR>> '''Screen output:'''

{{{
Traceback (most recent call last):
  File "./evt_slha_test.py", line 72, in <module>
    print "final answer", SMSmethods.SimEls(SMSTopList_SLHA[0].ElList[0],SMSTopList_event[0].ElList[0], order=False)
  File "/Users/kulkarni/SMSDecomposition/SMSmethods.py", line 498, in SimEls
    if SimParticles(ptcsA,ptcs) and mass == massA:
  File "/Users/kulkarni/SMSDecomposition/SMSmethods.py", line 553, in SimParticles
    if type(ptype2v[i]) == type(list()) and type(ptype2v[i][0]) == type(list()): isNested = True
IndexError: list index out of range
}}}
'''Machines tried:''' Suchi's mac<<BR>> '''Resolved:''' Yes    '''Date resolved:'''   <<BR>> '''Solution:'''

----------
'''Bug:''' SMSanalysis factory does not give results <<BR>> '''Submitted by:''' Suchi <<BR>> '''For:''' Andre, WW <<BR>> '''Input_file:''' DESY_stop.slha <<BR>> '''Number of events:''' 10k <<BR>> '''SMSGlobals options:''' Defaults <<BR>>

'''Screen output:'''

{{{
Suchitas-MacBook-Pro:SMSDecomposition kulkarni$ ./SMSmain.py
Error in <TH2F::Interpolate>: Cannot interpolate outside histogram domain.
Error in <TH2F::Interpolate>: Cannot interpolate outside histogram domain.
Error in <TH2F::Interpolate>: Cannot interpolate outside histogram domain.
Error in <TH2F::Interpolate>: Cannot interpolate outside histogram domain.
running pythia
try to run pythia_lhe at sqrt(s)=8 with 10000 events
done running
running pythia
try to run pythia_lhe at sqrt(s)=7 with 10000 events
done running
Number of Global topologies =  7
+----------+-----------+------------------------+-----------+--------------------------------+
| Topology | #Vertices |      #Insertions       | #Elements |         Sum of weights         |
+----------+-----------+------------------------+-----------+--------------------------------+
|    0     |   [2, 2]  |    [[2, 0], [2, 0]]    |     23    | {'7 TeV (LO)': 2.96E+01 [fb],  |
|          |           |                        |           |  '7 TeV (NLO)': 2.96E+01 [fb], |
|          |           |                        |           |  '8 TeV (LO)': 4.02E+01 [fb],  |
|          |           |                        |           |  '8 TeV (NLO)': 4.02E+01 [fb]} |
|    1     |   [1, 2]  |     [[0], [2, 0]]      |     12    | {'7 TeV (LO)': 3.11E+01 [fb],  |
|          |           |                        |           |  '7 TeV (NLO)': 3.11E+01 [fb], |
|          |           |                        |           |  '8 TeV (LO)': 4.24E+01 [fb],  |
|          |           |                        |           |  '8 TeV (NLO)': 4.24E+01 [fb]} |
|    2     |   [1, 2]  |     [[0], [1, 0]]      |     1     | {'7 TeV (LO)': 2.62E-01 [fb],  |
|          |           |                        |           |  '7 TeV (NLO)': 2.62E-01 [fb], |
|          |           |                        |           |  '8 TeV (LO)': 3.49E-01 [fb],  |
|          |           |                        |           |  '8 TeV (NLO)': 3.49E-01 [fb]} |
|    3     |   [2, 2]  |    [[1, 0], [1, 0]]    |     1     | {'7 TeV (LO)': 1.99E-01 [fb],  |
|          |           |                        |           |  '7 TeV (NLO)': 4.00E-01 [fb], |
|          |           |                        |           |  '8 TeV (LO)': 3.96E-01 [fb],  |
|          |           |                        |           |  '8 TeV (NLO)': 7.56E-01 [fb]} |
|    4     |   [2, 3]  |  [[1, 0], [1, 2, 0]]   |     8     | {'7 TeV (LO)': 1.05E+00 [fb],  |
|          |           |                        |           |  '7 TeV (NLO)': 2.11E+00 [fb], |
|          |           |                        |           |  '8 TeV (LO)': 2.09E+00 [fb],  |
|          |           |                        |           |  '8 TeV (NLO)': 3.99E+00 [fb]} |
|    5     |   [3, 3]  | [[1, 2, 0], [1, 2, 0]] |     7     | {'7 TeV (LO)': 1.23E+00 [fb],  |
|          |           |                        |           |  '7 TeV (NLO)': 2.47E+00 [fb], |
|          |           |                        |           |  '8 TeV (LO)': 2.44E+00 [fb],  |
|          |           |                        |           |  '8 TeV (NLO)': 4.67E+00 [fb]} |
|    6     |   [2, 2]  |    [[1, 0], [2, 0]]    |     1     | {'7 TeV (LO)': 2.76E-01 [fb],  |
|          |           |                        |           |  '7 TeV (NLO)': 2.76E-01 [fb], |
|          |           |                        |           |  '8 TeV (LO)': 3.63E-01 [fb],  |
|          |           |                        |           |  '8 TeV (NLO)': 3.63E-01 [fb]} |
+----------+-----------+------------------------+-----------+--------------------------------+
Total Number of Elements =  53
Total weight =  {'7 TeV (LO)': 6.38E+01 [fb], '8 TeV (LO)': 8.82E+01 [fb], '7 TeV (NLO)': 6.63E+01 [fb], '8 TeV (NLO)': 9.27E+01 [fb]}
+----------+---------+----------------+------------------+------------------+---------------------------+--------------------------------+
| Topology | Element | Particles B[0] |  Particles B[1]  |   Masses B[0]    |        Masses B[1]        |         Element Weight         |
+----------+---------+----------------+------------------+------------------+---------------------------+--------------------------------+
|    1     |    0    |       []       | [['jet', 'jet']] | [3.01E+02 [GeV]] | [3.07E+02 [GeV], 3.01E+02 | {'7 TeV (LO)': 6.32E+00 [fb],  |
|          |         |                |                  |                  |           [GeV]]          |  '7 TeV (NLO)': 6.32E+00 [fb], |
|          |         |                |                  |                  |                           |  '8 TeV (LO)': 8.41E+00 [fb],  |
|          |         |                |                  |                  |                           |  '8 TeV (NLO)': 8.41E+00 [fb]} |
|    1     |    1    |       []       |  [['nu', 'nu']]  | [3.01E+02 [GeV]] | [3.07E+02 [GeV], 3.01E+02 | {'7 TeV (LO)': 2.45E+00 [fb],  |
|          |         |                |                  |                  |           [GeV]]          |  '7 TeV (NLO)': 2.45E+00 [fb], |
|          |         |                |                  |                  |                           |  '8 TeV (LO)': 3.26E+00 [fb],  |
|          |         |                |                  |                  |                           |  '8 TeV (NLO)': 3.26E+00 [fb]} |
|    1     |    2    |       []       |  [['e+', 'e-']]  | [3.01E+02 [GeV]] | [3.07E+02 [GeV], 3.01E+02 | {'7 TeV (LO)': 4.09E-01 [fb],  |
|          |         |                |                  |                  |           [GeV]]          |  '7 TeV (NLO)': 4.09E-01 [fb], |
|          |         |                |                  |                  |                           |  '8 TeV (LO)': 5.44E-01 [fb],  |
|          |         |                |                  |                  |                           |  '8 TeV (NLO)': 5.44E-01 [fb]} |
|    1     |    3    |       []       | [['mu+', 'mu-']] | [3.01E+02 [GeV]] | [3.07E+02 [GeV], 3.01E+02 | {'7 TeV (LO)': 4.09E-01 [fb],  |
|          |         |                |                  |                  |           [GeV]]          |  '7 TeV (NLO)': 4.09E-01 [fb], |
|          |         |                |                  |                  |                           |  '8 TeV (LO)': 5.44E-01 [fb],  |
|          |         |                |                  |                  |                           |  '8 TeV (NLO)': 5.44E-01 [fb]} |
|    1     |    4    |       []       | [['ta+', 'ta-']] | [3.01E+02 [GeV]] | [3.07E+02 [GeV], 3.01E+02 | {'7 TeV (LO)': 2.20E-01 [fb],  |
|          |         |                |                  |                  |           [GeV]]          |  '7 TeV (NLO)': 2.20E-01 [fb], |
|          |         |                |                  |                  |                           |  '8 TeV (LO)': 2.92E-01 [fb],  |
|          |         |                |                  |                  |                           |  '8 TeV (NLO)': 2.92E-01 [fb]} |
|    1     |    5    |       []       | [['jet', 'jet']] | [3.01E+02 [GeV]] | [3.04E+02 [GeV], 3.01E+02 | {'7 TeV (LO)': 1.54E+01 [fb],  |
|          |         |                |                  |                  |           [GeV]]          |  '7 TeV (NLO)': 1.54E+01 [fb], |
|          |         |                |                  |                  |                           |  '8 TeV (LO)': 2.12E+01 [fb],  |
|          |         |                |                  |                  |                           |  '8 TeV (NLO)': 2.12E+01 [fb]} |
|    1     |    6    |       []       |  [['e+', 'nu']]  | [3.01E+02 [GeV]] | [3.04E+02 [GeV], 3.01E+02 | {'7 TeV (LO)': 1.90E+00 [fb],  |
|          |         |                |                  |                  |           [GeV]]          |  '7 TeV (NLO)': 1.90E+00 [fb], |
|          |         |                |                  |                  |                           |  '8 TeV (LO)': 2.51E+00 [fb],  |
|          |         |                |                  |                  |                           |  '8 TeV (NLO)': 2.51E+00 [fb]} |
|    1     |    7    |       []       | [['mu+', 'nu']]  | [3.01E+02 [GeV]] | [3.04E+02 [GeV], 3.01E+02 | {'7 TeV (LO)': 1.90E+00 [fb],  |
|          |         |                |                  |                  |           [GeV]]          |  '7 TeV (NLO)': 1.90E+00 [fb], |
|          |         |                |                  |                  |                           |  '8 TeV (LO)': 2.51E+00 [fb],  |
|          |         |                |                  |                  |                           |  '8 TeV (NLO)': 2.51E+00 [fb]} |
|    1     |    8    |       []       | [['ta+', 'nu']]  | [3.01E+02 [GeV]] | [3.04E+02 [GeV], 3.01E+02 | {'7 TeV (LO)': 5.75E-01 [fb],  |
|          |         |                |                  |                  |           [GeV]]          |  '7 TeV (NLO)': 5.75E-01 [fb], |
|          |         |                |                  |                  |                           |  '8 TeV (LO)': 7.62E-01 [fb],  |
|          |         |                |                  |                  |                           |  '8 TeV (NLO)': 7.62E-01 [fb]} |
|    1     |    9    |       []       |  [['e-', 'nu']]  | [3.01E+02 [GeV]] | [3.04E+02 [GeV], 3.01E+02 | {'7 TeV (LO)': 6.74E-01 [fb],  |
|          |         |                |                  |                  |           [GeV]]          |  '7 TeV (NLO)': 6.74E-01 [fb], |
|          |         |                |                  |                  |                           |  '8 TeV (LO)': 1.02E+00 [fb],  |
|          |         |                |                  |                  |                           |  '8 TeV (NLO)': 1.02E+00 [fb]} |
|    1     |    10   |       []       | [['mu-', 'nu']]  | [3.01E+02 [GeV]] | [3.04E+02 [GeV], 3.01E+02 | {'7 TeV (LO)': 6.74E-01 [fb],  |
|          |         |                |                  |                  |           [GeV]]          |  '7 TeV (NLO)': 6.74E-01 [fb], |
|          |         |                |                  |                  |                           |  '8 TeV (LO)': 1.02E+00 [fb],  |
|          |         |                |                  |                  |                           |  '8 TeV (NLO)': 1.02E+00 [fb]} |
|    1     |    11   |       []       | [['ta-', 'nu']]  | [3.01E+02 [GeV]] | [3.04E+02 [GeV], 3.01E+02 | {'7 TeV (LO)': 2.05E-01 [fb],  |
|          |         |                |                  |                  |           [GeV]]          |  '7 TeV (NLO)': 2.05E-01 [fb], |
|          |         |                |                  |                  |                           |  '8 TeV (LO)': 3.09E-01 [fb],  |
|          |         |                |                  |                  |                           |  '8 TeV (NLO)': 3.09E-01 [fb]} |
|   ---    |   ---   |      ---       |       ---        |       ---        |            ---            |              ---               |
+----------+---------+----------------+------------------+------------------+---------------------------+--------------------------------+








---------------Analysis Label =  ATLAS_CONF_2013_037:T2tt
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  ATLAS_CONF_2013_037:T6bbWW
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  ATLAS_CONF_2013_024:T2tt
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  MultiLepton8TeV:T1tttt
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  LeptonicStop8TeV:T2tt
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  LeptonicStop8TeV:T6bbWW
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  RA4LS8TeV:T1tttt
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  ATLAS_CONF_2012_166:T2tt
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  ATLAS_CONF_2012_166:T6bbWW
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  ATLAS_CONF_2013_025:T6ttZZ
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  alphaT:T1tttt
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  alphaT:T2tt
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  alphaT:T1bbbb
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  alphaT:T2
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  alphaT:T1
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  alphaT:T2bb
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  ATLAS_CONF_2013_001:T2bb
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  ATLAS_CONF_2013_007:T8ChiSlep
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  ATLAS_CONF_2013_007:T1tttt
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  ATLAS_CONF_2013_007:T6ttWW
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  ATLAS_CONF_2013_007:T1tbtb
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  ATLAS_CONF_2013_007:T7ChiSlep
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  ATLAS_CONF_2013_007:T5WW
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  ATLAS_CONF_2013_028:TChiChipmStauL
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  ATLAS_CONF_2013_028:TChipChimStauSnu
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  Weakinos8TeV:TChiwz
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  Weakinos8TeV:TChiChipmStauStau
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  Weakinos8TeV:TSlepSlep
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  Weakinos8TeV:TChipChimSlepSnu
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  Weakinos8TeV:TChiChipmSlepL
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  Weakinos8TeV:TChiChipmSlepStau
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  RA2b8TeV:T1bbbb
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  RA2b8TeV:T1tttt
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  alphaT8TeV:T1tttt
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  alphaT8TeV:T2tt
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  alphaT8TeV:T1bbbb
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  alphaT8TeV:T2
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  alphaT8TeV:T1
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  alphaT8TeV:T2bb
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  ATLAS_CONF_2012_105:T1tttt
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
---------------Analysis Label =  RA48TeV:T1tttt
+--------+------------+------+-------------------+---------------------+
| Result | Conditions | Mass | Theoretical Value | Experimental Limits |
+--------+------------+------+-------------------+---------------------+
+--------+------------+------+-------------------+---------------------+
}}}
'''Machines tried:''' Suchi's mac and SModelS (outputs are slightly different but the moral of the story is the same)<<BR>> '''Resolved:''' No    '''Date resolved:'''   <<BR>> '''Solution:'''

----------
'''Bug:''' Topology results with more than one intermediate particles don't get processed  <<BR>> '''Submitted by:''' Suchi <<BR>> '''For:''' Andre, WW <<BR>> '''Input_file:''' slepton_debug.slha <<BR>> '''Number of events:''' 10k <<BR>> '''SMSGlobals options:''' Defaults <<BR>>

'''Screen output:'''

{{{
Analysis Label =  ATLAS_CONF_2013_007:T8ChiSlep
Traceback (most recent call last):
  File "./SMSmain.py", line 117, in <module>
    theoRes = SMSmethods.EvalRes(res,Analysis)  #Theoretical values for result and conditions
  File "/Users/kulkarni/SMSDecomposition/SMSmethods.py", line 925, in EvalRes
    MCluster = DoCluster(Goodmasses,MassDist,dmin)
  File "/Users/kulkarni/SMSDecomposition/SMSmethods.py", line 752, in DoCluster
    line.append(Distfunc(objlist[i],objlist[j]))
  File "/Users/kulkarni/SMSDecomposition/SMSmethods.py", line 676, in MassDist
    for iana in range(len(xmass1)):
TypeError: object of type 'bool' has no len()
}}}
'''Machines tried:''' Both my mac machine and SModelS <<BR>> '''Resolved:''' YES    '''Date resolved:'''  5-May-2013 <<BR>> '''Solution:''' Escape condition in SMSmain.py implemented and analysis selection in SMSAnalysisFactory increased.

----------
'''Bug:''' Updated code / SLHA decomposition issues <<BR>> '''Submitted by:''' Suchi <<BR>> '''For:''' Andre <<BR>> '''Input_file:''' [[attachment:ATLAS_CONF_2013_028_bug.slha]] <<BR>> '''Number of events:''' 10k <<BR>> '''SMSGlobals options:''' Defaults <<BR>> '''Screen output:'''

{{{
Suchitas-MacBook-Pro:SMSDecomposition kulkarni$ ./SMSmain.py
SMSmethods.py: GetPlots: Histogram for  T2tt  in  LeptonicStop8TeV  for run  None  not found
SMSmethods.py: GetPlots: Histogram for  T6bbww  in  LeptonicStop8TeV  for run  8TeV  not found
running pythia
try to run pythia_lhe at sqrt(s)=8 with 10000 events
done running
running pythia
try to run pythia_lhe at sqrt(s)=7 with 10000 events
done running
SLHAdecomp: unknown particle: -1000001
Traceback (most recent call last):
  File "./SMSmain.py", line 71, in <module>
    for i in range(len(SMSTopList)):
TypeError: object of type 'bool' has no len()
}}}
'''Machines tried:''' Suchi's mac and SModelS <<BR>> '''Resolved:''' Yes    '''Date resolved:''' 15-May-2013  <<BR>> '''Solution:''' Reven dictionary in SMSMethods contains no anti-squark with pdgid -1000001. A typo corrected. <<BR>>

----------
'''Bug:''' Updated code SMSAnalysisFactory issue <<BR>> '''Submitted by:''' Suchi <<BR>> '''For:''' WW, UnD <<BR>> '''Input_file:''' [[attachment:ATLAS_CONF_2013_028_bug.slha]] <<BR>> '''Number of events:''' 10k <<BR>> '''SMSGlobals options:''' Defaults <<BR>> '''Screen output:'''

{{{
Suchitas-MacBook-Pro:SMSDecomposition kulkarni$ ./SMSmain.py
SMSmethods.py: GetPlots: Histogram for  T2tt  in  LeptonicStop8TeV  for run  None  not found
SMSmethods.py: GetPlots: Histogram for  T6bbww  in  LeptonicStop8TeV  for run  8TeV  not found
running pythia
try to run pythia_lhe at sqrt(s)=8 with 10000 events
done running
running pythia
try to run pythia_lhe at sqrt(s)=7 with 10000 events
done running
SLHAdecomp: unknown particle: -1000001
Traceback (most recent call last):
  File "./SMSmain.py", line 71, in <module>
    for i in range(len(SMSTopList)):
TypeError: object of type 'bool' has no len()
Suchitas-MacBook-Pro:SMSDecomposition kulkarni$ ./SMSmain.py
Traceback (most recent call last):
  File "./SMSmain.py", line 16, in <module>
    SMSanalyses.load()
  File "/Users/kulkarni/SMSDecomposition/SMSAnalysisFactory.py", line 63, in load
    Analysis.Top.B[branch].vertnumb = len(constrarray[branch])+1    #Number of vertices of branch
AttributeError: GTop instance has no attribute 'B'
}}}
'''Machines tried:''' Suchi's mac and SModelS <<BR>> '''Resolved:''' Yes    '''Date resolved:''' 16th may  <<BR>> '''Solution:''' updated SMSAnalysisFactory to new class structure <<BR>>

----------
'''Bug:''' Units from SMSAnalysisFactory do not seem to work <<BR>> '''Submitted by:''' Suchi <<BR>> '''For:''' WW or UND <<BR>> '''Input_file:''' susyhit_slha.out <<BR>> '''Number of events:''' 10k <<BR>> '''SMSGlobals options:''' Defaults <<BR>> '''Screen output:'''

{{{
Traceback (most recent call last):
  File "./SMSmain.py", line 115, in <module>
    theoRes = SMSmethods.!EvalRes(res,Analysis)  #Theoretical values for result and conditions
  File "/Users/kulkarni/SMSDecomposition/SMSmethods.py", line 918, in !EvalRes
    MCluster = !DoCluster(Goodmasses,!MassDist,dmin)
  File "/Users/kulkarni/SMSDecomposition/SMSmethods.py", line 745, in !DoCluster
    line.append(Distfunc(objlist[i],objlist[j]))
  File "/Users/kulkarni/SMSDecomposition/SMSmethods.py", line 665, in !MassDist
    xmass1 = SMSgetlimit.!GetPlotLimit(mass1,Dana[0],Dana[1])
  File "/Users/kulkarni/SMSDecomposition/SMSgetlimit.py", line 73, in !GetPlotLimit
    limits.append([analyses,SMSResults.getUpperLimit(analyses,CMSlabel,mx, my, run)])
  File "/Users/kulkarni/SMSDecomposition/SMSResults.py", line 205, in !getUpperLimit
    return getUpperLimitFromDictionary ( analysis, topo, mx, my, run, interpolate )
  File "/Users/kulkarni/SMSDecomposition/SMSResults.py", line 187, in !getUpperLimitFromDictionary
    if mx==None: return Dict
  File "build/bdist.macosx-10.7-intel/egg/unum/__init__.py", line 352, in __cmp__

  File "build/bdist.macosx-10.7-intel/egg/unum/__init__.py", line 269, in matchUnits

unum.!IncompatibleUnitsError: [GeV] can't be converted to []
}}}
'''Machines tried:''' Both my mac machine and SModelS <<BR>> '''Resolved:''' Yes  '''Date resolved:''' Unknown <<BR>>  '''Comment:''' cannot reproduce, please upload slha file (WW)<<BR>>  '''Comment:''' The issue resolved itself somehow, no idea how it has happened. (SuK)

----------
'''Bug:''' SMSFactory does not seem to work <<BR>> '''Submitted by:''' Suchi <<BR>> '''For:''' WW, UnD <<BR>> '''Input_file:''' [[attachment:DESY_stop.slha]] <<BR>> '''Number of events:''' 100 <<BR>> '''SMSGlobals options:''' Defaults <<BR>> '''Screen output:'''

{{{
Now generate elements
GenerateElements: Wrong syntax
[SMSHelpers.py] error: dictionary file /afs/hephy.at/user/w/walten/public/sms//None/ATLAS_CONF_2012_166/sms.py doesnt exist
[SMSHelpers.py] error: dictionary file /afs/hephy.at/user/w/walten/public/sms//None/ATLAS_CONF_2013_037/sms.py doesnt exist
GenerateElements: Wrong syntax
running pythia
}}}
'''Machines tried:''' Both Suchi's mac machine and SModelS <<BR>> '''Resolved:''' Yes    '''Date resolved:''' may 17th   <<BR>> '''Solution:''' the ATLAS results were looked for in the wrong directory
