#!/usr/bin/env python

import SMSglobals, sys, SMSmethods, SMSgetlimit
from prettytable import PrettyTable
from SMSpprint import wrap, MyPrettyPrinter
import SMSDecomp
from SMSHelpers import addunit

import SMSxsec_suchi as SMSxsec

import SMSanalyses ## SuK/AL descriptions
#import SMSAnalysisFactory as SMSanalyses ## UND/WW descriptions


#PYTHIA must have MSTP(42)=0 ! no mass smearing (narrow width approximation)
#Initialize global variables:
SMSglobals.initglob()
#Creat analyses list:
SMSanalyses.load()


#Generate events and compute cross-sections:
nevts = 5
slhafile = "AndreSLHA/DESY_stop.slha"
Wv = SMSxsec.pytinit(nevts,slhafile,rpythia = True, donlo = True)
W = Wv["Wdic"]
Xsec = Wv["Xsecdic"]
lhefile = Wv["lhefile"]

sigmacut = addunit(0.01,'fb')  # Maximum cross-section*BR to be included
SMSTopList_SLHA = SMSDecomp.SLHAdecomp(slhafile,Xsec,sigmacut)

SMSTopList_event = SMSDecomp.LHEdecomp(lhefile,W,nevts)    

eltot_SLHA = eltot_evt = 0
totweight_SLHA = []
        
print "number of SLHA topologies", len(SMSTopList_SLHA)
print "numer of event topologies", len(SMSTopList_event)
#Print element list for Topology[i]:    
for i in range(len(SMSTopList_SLHA)):
    eltot_SLHA += len(SMSTopList_SLHA[i].ElList)

for i in range(len(SMSTopList_event)):
    eltot_evt+= len(SMSTopList_event[i].ElList)

EvElement_table = PrettyTable(["Topology","Element","Particles B[0]","Particles B[1]", "Masses B[0]","Masses B[1]","Element Weight"])


SMSTopList=SMSTopList_event
for i in range(len(SMSTopList_event)):
    for j in range(len(SMSTopList[i].ElList)):
        EvElement_table.add_row([i,j,SMSTopList[i].ElList[j].B[0].particles,SMSTopList[i].ElList[j].B[1].particles,wrap(MyPrettyPrinter().pformat(SMSTopList[i].ElList[j].B[0].masses),width=25),wrap(MyPrettyPrinter().pformat(SMSTopList[i].ElList[j].B[1].masses),width=25),wrap(MyPrettyPrinter().pformat(SMSTopList[i].ElList[j].weight),width=30)])
        EvElement_table.add_row(["---","---","---","---","---","---","---"])    


print "Number of Global topologies = ",len(SMSTopList)          
print(EvElement_table)


'''for i in range(len(SMSTopList_SLHA)):
    for m in range(len(SMSTopList_event)):
        for j in range(len(SMSTopList_SLHA[i].ElList)):
            for k in range(len(SMSTopList_event[m].ElList)):
                print "SMSTopList_SLHA[i].ElList[j]", SMSTopList_SLHA[i].ElList[j]
                print "SMSTopList_event[m].ElList[k]", SMSTopList_event[m].ElList[k]
                print "final answer", SMSmethods.SimEls(SMSTopList_SLHA[i].ElList[j],SMSTopList_event[m].ElList[k], order=False)'''


print "SMSTopList_SLHA[i].ElList[j]", SMSTopList_SLHA[0].ElList[0]
print "SMSTopList_event[m].ElList[k]", SMSTopList_event[0].ElList[0]
print "final answer", SMSmethods.SimEls(SMSTopList_SLHA[0].ElList[0],SMSTopList_event[0].ElList[0], order=False)

            
print "total number of elements", eltot_evt, "for event based decomposition and", eltot_SLHA, "for SLHA based"
sys.exit()

