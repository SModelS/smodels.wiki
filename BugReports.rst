= Bug Reports =

This page will keep track of bugs found in the code while testing. The bug found should be descried or the screen output should be pasted along with the options in SMSGlobal.py file, like !DoCompress or !DoInvisible turned on or not. If possible the questions can be directed to specific person/team. Do not forget to attach the slha file used when the bug was found. 

= Open Issues =

'''Bug:''' Inconsistant output for the analysis ATLAS_CONF_2013_028:TChiChipmStauL <<BR>>
'''Submitted by:''' Suchi <<BR>>
'''For:''' Andre, WW <<BR>>
'''Input_file:''' [[attachment:ATLAS_CONF_2013_028_bug.slha]] <<BR>>
'''Number of events:''' 10k <<BR>>
'''SMSGlobals options:''' Defaults <<BR>>

'''Screen output:'''
{{{
---------------Analysis Label =  ATLAS_CONF_2013_028:TChiChipmStauL
GetPlotLimit: Number of intermediate masses do not match histogram
GetPlotLimit: Number of intermediate masses do not match histogram
GetPlotLimit: Number of intermediate masses do not match histogram
GetPlotLimit: Number of intermediate masses do not match histogram
}}}

'''Machines tried:''' Both Suchi's mac machine and SModelS <<BR>>
'''Resolved:''' No    '''Date resolved:'''   <<BR>>
'''Solution:''' 
'''Suggestion:''' check info.txt for this analysis, it should have something like, x: TChiChipmStauStauL: 050, TChipChimSlepSnu: 050, TChiChipmStauL: 050 (UnD/WW can you confirm?) <<BR>>


-------------------------------------------------------------------------------------------------------------------------
'''Bug:''' SimEls and EqualEls has problems with order = False option <<BR>>
'''Submitted by:''' Suchi <<BR>>
'''For:''' Andre <<BR>>
'''Input_file:''' [[attachment:DESY_stop.slha]] <<BR>>
'''Code_file:''' [[attachment:SimElms.py]] <<BR>>
'''Number of events:''' 10k <<BR>>
'''SMSGlobals options:''' Defaults <<BR>>
'''Screen output:''' 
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
'''Machines tried:''' Suchi's mac<<BR>>
'''Resolved:''' No    '''Date resolved:'''   <<BR>>
'''Solution:''' 
-------------------------------------------------------------------------------------------------------------------------
'''Bug:''' SMSFactory does not seem to work <<BR>>
'''Submitted by:''' Suchi <<BR>>
'''For:''' WW, UnD <<BR>>
'''Input_file:''' [[attachment:DESY_stop.slha]] <<BR>>
'''Number of events:''' 100 <<BR>>
'''SMSGlobals options:''' Defaults <<BR>>
'''Screen output:''' 
{{{
Now generate elements
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
[SMSHelpers.py] error: dictionary file /afs/hephy.at/user/w/walten/public/sms//None/ATLAS_CONF_2013_007/sms.py doesnt exist
GenerateElements: Wrong syntax
[SMSHelpers.py] error: dictionary file /afs/hephy.at/user/w/walten/public/sms//None/ATLAS_CONF_2013_024/sms.py doesnt exist
[SMSHelpers.py] error: dictionary file /afs/hephy.at/user/w/walten/public/sms//None/ATLAS_CONF_2012_166/sms.py doesnt exist
[SMSHelpers.py] error: dictionary file /afs/hephy.at/user/w/walten/public/sms//None/ATLAS_CONF_2013_037/sms.py doesnt exist
GenerateElements: Wrong syntax
[SMSHelpers.py] error: dictionary file /afs/hephy.at/user/w/walten/public/sms//None/ATLAS_CONF_2013_037/sms.py doesnt exist
[SMSHelpers.py] error: dictionary file /afs/hephy.at/user/w/walten/public/sms//None/ATLAS_CONF_2012_166/sms.py doesnt exist
GenerateElements: Wrong syntax
[SMSHelpers.py] error: dictionary file /afs/hephy.at/user/w/walten/public/sms//None/ATLAS_CONF_2013_007/sms.py doesnt exist
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
[SMSHelpers.py] error: dictionary file /afs/hephy.at/user/w/walten/public/sms//None/ATLAS_CONF_2013_007/sms.py doesnt exist
GenerateElements: Wrong syntax
[SMSHelpers.py] error: dictionary file /afs/hephy.at/user/w/walten/public/sms//None/ATLAS_CONF_2013_024/sms.py doesnt exist
[SMSHelpers.py] error: dictionary file /afs/hephy.at/user/w/walten/public/sms//None/ATLAS_CONF_2012_166/sms.py doesnt exist
[SMSHelpers.py] error: dictionary file /afs/hephy.at/user/w/walten/public/sms//None/ATLAS_CONF_2013_037/sms.py doesnt exist
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
[SMSHelpers.py] error: dictionary file /afs/hephy.at/user/w/walten/public/sms//None/ATLAS_CONF_2013_001/sms.py doesnt exist
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
[SMSHelpers.py] error: dictionary file /afs/hephy.at/user/w/walten/public/sms//None/ATLAS_CONF_2013_007/sms.py doesnt exist
GenerateElements: Wrong syntax
[SMSHelpers.py] error: dictionary file /afs/hephy.at/user/w/walten/public/sms//None/ATLAS_CONF_2013_007/sms.py doesnt exist
GenerateElements: Wrong syntax
[SMSHelpers.py] error: dictionary file /afs/hephy.at/user/w/walten/public/sms//None/ATLAS_CONF_2013_007/sms.py doesnt exist
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
[SMSHelpers.py] error: dictionary file /afs/hephy.at/user/w/walten/public/sms//None/ATLAS_CONF_2013_007/sms.py doesnt exist
GenerateElements: Wrong syntax
[SMSHelpers.py] error: dictionary file /afs/hephy.at/user/w/walten/public/sms//None/ATLAS_CONF_2013_007/sms.py doesnt exist
GenerateElements: Wrong syntax
[SMSHelpers.py] error: dictionary file /afs/hephy.at/user/w/walten/public/sms//None/ATLAS_CONF_2013_024/sms.py doesnt exist
[SMSHelpers.py] error: dictionary file /afs/hephy.at/user/w/walten/public/sms//None/ATLAS_CONF_2012_166/sms.py doesnt exist
[SMSHelpers.py] error: dictionary file /afs/hephy.at/user/w/walten/public/sms//None/ATLAS_CONF_2013_037/sms.py doesnt exist
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
[SMSHelpers.py] error: dictionary file /afs/hephy.at/user/w/walten/public/sms//None/ATLAS_CONF_2013_001/sms.py doesnt exist
GenerateElements: Wrong syntax
GenerateElements: Wrong syntax
[SMSHelpers.py] error: dictionary file /afs/hephy.at/user/w/walten/public/sms//None/ATLAS_CONF_2013_007/sms.py doesnt exist
running pythia
try to run pythia_lhe at sqrt(s)=8 with 100 events
done running
running pythia
try to run pythia_lhe at sqrt(s)=7 with 100 events
done running
Number of Global topologies =  7
+----------+-----------+------------------------+-----------+-----------------------+
| Topology | #Vertices |      #Insertions       | #Elements |     Sum of weights    |
+----------+-----------+------------------------+-----------+-----------------------+
|    0     |   [2, 2]  |    [[2, 0], [2, 0]]    |     23    |  {'7 TeV (LO)': 30.7, |
|          |           |                        |           |  '7 TeV (NLO)': 30.7, |
|          |           |                        |           |   '8 TeV (LO)': 38.8, |
|          |           |                        |           |  '8 TeV (NLO)': 38.8} |
|    1     |   [1, 2]  |     [[0], [2, 0]]      |     12    |  {'7 TeV (LO)': 33.0, |
|          |           |                        |           |  '7 TeV (NLO)': 33.0, |
|          |           |                        |           |   '8 TeV (LO)': 41.7, |
|          |           |                        |           |  '8 TeV (NLO)': 41.7} |
|    2     |   [1, 2]  |     [[0], [1, 0]]      |     1     |  {'7 TeV (LO)': 0.2,  |
|          |           |                        |           |   '7 TeV (NLO)': 0.2, |
|          |           |                        |           |   '8 TeV (LO)': 0.3,  |
|          |           |                        |           |   '8 TeV (NLO)': 0.3} |
|    3     |   [2, 2]  |    [[1, 0], [1, 0]]    |     1     |  {'7 TeV (LO)': 0.1,  |
|          |           |                        |           |   '7 TeV (NLO)': 0.1, |
|          |           |                        |           |   '8 TeV (LO)': 0.5,  |
|          |           |                        |           |   '8 TeV (NLO)': 1.0} |
|    4     |   [2, 3]  |  [[1, 0], [1, 2, 0]]   |     8     |  {'7 TeV (LO)': 0.4,  |
|          |           |                        |           |   '7 TeV (NLO)': 0.8, |
|          |           |                        |           |   '8 TeV (LO)': 2.9,  |
|          |           |                        |           |   '8 TeV (NLO)': 5.5} |
|    5     |   [3, 3]  | [[1, 2, 0], [1, 2, 0]] |     7     |  {'7 TeV (LO)': 0.5,  |
|          |           |                        |           |   '7 TeV (NLO)': 1.0, |
|          |           |                        |           |   '8 TeV (LO)': 3.5,  |
|          |           |                        |           |   '8 TeV (NLO)': 6.8} |
|    6     |   [2, 2]  |    [[1, 0], [2, 0]]    |     1     |  {'7 TeV (LO)': 0.2,  |
|          |           |                        |           |   '7 TeV (NLO)': 0.2, |
|          |           |                        |           |   '8 TeV (LO)': 0.3,  |
|          |           |                        |           |   '8 TeV (NLO)': 0.3} |
+----------+-----------+------------------------+-----------+-----------------------+
Total Number of Elements =  53
Total weight =  {'7 TeV (LO)': 65.08952352425483, '8 TeV (LO)': 88.1869574376009, '7 TeV (NLO)': 66.10487159443655, '8 TeV (NLO)': 94.5103000452622}

 
 

+----------+---------+--------+----------------+
| Analyses | Element | Masses | Element Weight |
+----------+---------+--------+----------------+
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
|   ---    |   ---   |  ---   |      ---       |
+----------+---------+--------+----------------+
}}}
'''Machines tried:''' Both Suchi's mac machine and SModelS <<BR>>
'''Resolved:''' No    '''Date resolved:'''   <<BR>>
'''Solution:''' 


-------------------------------------------------------------------------------------------------------------------------


= Closed Reports =

'''Bug:''' Topology results with more than one intermediate particles don't get processed  <<BR>>
'''Submitted by:''' Suchi <<BR>>
'''For:''' Andre, WW <<BR>>
'''Input_file:''' slepton_debug.slha <<BR>>
'''Number of events:''' 10k <<BR>>
'''SMSGlobals options:''' Defaults <<BR>>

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
'''Machines tried:''' Both my mac machine and SModelS <<BR>>
'''Resolved:''' YES    '''Date resolved:'''  5-May-2013 <<BR>>
'''Solution:''' Escape condition in SMSmain.py implemented and analysis selection in SMSAnalysisFactory increased. 

-------------------------------------------------------------------------------------------------------------------------
'''Bug:''' Updated code / SLHA decomposition issues <<BR>>
'''Submitted by:''' Suchi <<BR>>
'''For:''' Andre <<BR>>
'''Input_file:''' [[attachment:ATLAS_CONF_2013_028_bug.slha]] <<BR>>
'''Number of events:''' 10k <<BR>>
'''SMSGlobals options:''' Defaults <<BR>>
'''Screen output:''' 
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

'''Machines tried:''' Suchi's mac and SModelS <<BR>>
'''Resolved:''' Yes    '''Date resolved:''' 15-May-2013  <<BR>>
'''Solution:''' Reven dictionary in SMSMethods contains no anti-squark with pdgid -1000001. A typo corrected. <<BR>>


-------------------------------------------------------------------------------------------------------------------------
'''Bug:''' Updated code SMSAnalysisFactory issue <<BR>>
'''Submitted by:''' Suchi <<BR>>
'''For:''' WW, UnD <<BR>>
'''Input_file:''' [[attachment:ATLAS_CONF_2013_028_bug.slha]] <<BR>>
'''Number of events:''' 10k <<BR>>
'''SMSGlobals options:''' Defaults <<BR>>
'''Screen output:''' 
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
'''Machines tried:''' Suchi's mac and SModelS <<BR>>
'''Resolved:''' Yes    '''Date resolved:''' 16th may  <<BR>>
'''Solution:''' updated SMSAnalysisFactory to new class structure <<BR>>

-------------------------------------------------------------------------------------------------------------------------
'''Bug:''' Units from SMSAnalysisFactory do not seem to work <<BR>>
'''Submitted by:''' Suchi <<BR>>
'''For:''' WW or UND <<BR>>
'''Input_file:''' susyhit_slha.out <<BR>>
'''Number of events:''' 10k <<BR>>
'''SMSGlobals options:''' Defaults <<BR>>
'''Screen output:''' 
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

'''Machines tried:''' Both my mac machine and SModelS <<BR>>
'''Resolved:''' Yes  '''Date resolved:''' Unknown <<BR>> 
'''Comment:''' cannot reproduce, please upload slha file (WW)<<BR>> 
'''Comment:''' The issue resolved itself somehow, no idea how it has happened. (SuK)
