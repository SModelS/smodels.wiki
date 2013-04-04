#acl +Known:read,write,revert -All:write,read Default 

== People: ==

 * SuK - [[SuchitaKulkarni|Suchita]] (theory)
 * AL - [[Andre Lessa|Andre]] (theory)
 * SK - Sabine (theory)
 * UND - [[UND|Ursula und Doris]] (experiment)
 * WW - [[walten|Wolfgang]] (experiment)


== To do list: ==

'''Fundamental code parts:'''
 * Check T2tt results in detail versus Walkding (AL, SuK)
 * Verify implementation of T2tt (check experimental analyses and verify charge and/or other assumptions) (all?)
 * Implement regression tests (UND)
 * Function interpolation for experimental limits in case of intermediate mass scales (WW)
 * Write the facilities needed to be able to describe the results in Grenoble language, in the SMS database (WW)
 * We need code that helps us dealing with the combinatorics (AL)

'''Essential results:'''
 * Identify the experimental results that are mission-critical; add all the necessary info in the Grenoble language to the database; validate these results in our database (all?)

'''Important code improvements:'''
 * Theoretical histograms for mass combination (AL)
 * Correct output in GetPlotLimits for cases where limits do not apply
 * Implement the third generation results in SMSanalyses.py (SuK,UND)
 * Finish the cross section code (SuK)
 * Remove the pdg id queries from the topology matching code (UND) 
 * Equal mass not completely sorted - the original problem of combining masses still exists, but now at the analysis (right now the result is order dependent)
 * Check the matching code between Andre's decomposition and CMS topology names (UND,WW)

'''Other !ToDos:'''
 * Set up a proposal for DESY talk (SuK writes it, SK, AL, WW revise it)
 * Keep a dictionary for the translation like T1 = this Andre topology and this Andre element (do a wiki page?) look up the example sent by Andre (but put up the CMS label column first) [[attachment:SMStable.pdf]]. I will start the effort here: SmsDictionary
'''Others/observations:'''
 * Class Eanalysis in SMSmethods.py (see newest svn) now has a new variable called masscomp, which can be used to define "equal masses" in an analyses-dependent way. Right now there is a default value for all analyses (defined in the class declaration in SMSmethods.py), but eventually we will have to include this information for each independent analyses (or even for each result?)
||<style="color: #00FF00;">Comment WW: equal masses is very situation-specific, so do we maybe want to not just a single delta_m parameter, but separate functions for the individual results? In order to have maximum flexibility? ||



== Done: ==
 * Make sure UND know how to access the results (WW,UND)
 * Why does SMSanalyses talk about "analyses", not about "results"? (AL) -> By "analyses" I strictly mean a list of results (aka plots) with a common global topology. Each "result" in this list should have a one-to-one correspondence to a plot (see updated syntax in SMSanalyses.py)
 * Write function which goes to a specific plot and get the result for a specific mass array ((m1,m2,m3..),(mA,mB,mC,..)) (AL)
 * Discuss how to treat conditions and constrained elements/results 
     > Done case by case at the database level and then automatized to generate the SMSanalyses file (WW,UND)
     > Done case by case directly at the SMSanalyses file for double checking (AL, SuK)
 * Discuss how to combine masses at the results level:
    > Generate theoretical histogram with binning identical to the plot histograms (AL)
