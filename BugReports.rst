This page will keep track of bugs found in the code while testing. The bug found should be descried or the screen output should be pasted along with the options in SMSGlobal.py file, like !DoCompress or !DoInvisible turned on or not. If possible the questions can be directed to specific person/team. Do not forget to attach the slha file used when the bug was found. 

'''Bug:''' Units from SMSAnalysisFactory do not seem to work <<BR>>
'''Submitted by:''' Suchi <<BR>>
'''For:''' WW or UND <<BR>>
'''Input_file:''' susyhit_slha.out <<BR>>
'''Number of events:''' 10k <<BR>>
'''SMSGlobals options:''' Defaults <<BR>>
'''Screen output:''' 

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

'''Machines tried:''' Both my mac machine and SModelS <<BR>>
'''Resolved:''' No  '''Date resolved:''' <<BR>>
'''Comment:''' cannot reproduce, please upload slha file (WW)

-------------------------------------------------------------------------------------------------------------------------
'''Bug:''' Topology results with more than one intermediate particles don't get processed  <<BR>>
'''Submitted by:''' Suchi <<BR>>
'''For:''' Andre, WW <<BR>>
'''Input_file:''' slepton_debug.slha <<BR>>
'''Number of events:''' 10k <<BR>>
'''SMSGlobals options:''' Defaults <<BR>>

'''Screen output:'''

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

'''Machines tried:''' Both my mac machine and SModelS <<BR>>
'''Resolved:''' YES    '''Date resolved:'''  5-May-2013 <<BR>>
'''Solution:''' Escape condition in SMSmain.py implemented and analysis selection in SMSAnalysisFactory increased. 


-------------------------------------------------------------------------------------------------------------------------
'''Bug:''' Inconsistant output for the analysis ATLAS_CONF_2013_028:TChiChipmStauL <<BR>>
'''Submitted by:''' Suchi <<BR>>
'''For:''' Andre, WW <<BR>>
'''Input_file:''' slepton_debug.slha <<BR>>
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
'''SLHA_file:''' [[attachment:ATLAS_CONF_2013_028_bug.slha]]
