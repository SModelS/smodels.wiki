#acl +DeveloperGroup:read,write,revert -All:write,read Default
<<LockedPage()>>

== Physics ToDo list ==

=== pMSSM results, update April 2017 ===

 1. Split results in 'official', fastlim and hm-EM to show relative impact of the latter two categories.

 1. What is the origin of the ((),())((jet),(jet)) signature? Could it be gluino-neutralino associated production? ''(nb: replaced square by normal brackets to avoid hyperlink in wiki syntax)''

   * There was a small issue in tracing the missing topologies; should be fixed now. Need to re-run these points to take a closer look.

 1. Why is the fraction of excluded points (as compared to ATLAS) so much worse for gluino masses of 1-1.5 TeV than for lighter ones? Check r to see how close to exclusion we are.

 1. Why do light charge leptons of order 200 GeV escape exclusion. Could it be a cross section effect (Would 20% EW corrections change anything?) Again, check r values, but also what are the slepton decays for not excluded points.  

   * These are RH sleptons. Their cross section in the .slha files is way below the excluded one.
 
   * For example, at m(sl)=150 GeV, the dilepton+MET cross section excluded by CMS-SUS-13-006 is ~23 fb for a massless LSP. The pair-production cross section for LH sleptons is ~27 fb, but that for RH ones only 12 fb, see https://twiki.cern.ch/twiki/bin/view/CMSPublic/Sleptons. So the LH case is excluded by the CMS analysis, the RH one not.  

   * However, we do have a problem here. It appears that the (RH?) slepton pair-production cross section is not computed correctly in the current pMSSM scan. For the dubious points with light RH sleptons, their cross section is a factor 3-4 too low. Andre figured that there is a bug in the "fixed" Pythia8 version and contacted Nishita. 

 1. Similar for light charginos -- there are plenty of light chargino points which should be excluded by naive considerations. Why are they not?


=== pMSSM scan, update January 2017 ===

Open questions:

 1. LO cross section calculation in Pythia for split squark spectra. Per default, Pythia6 takes the supR  mass as the reference for initialising the phase space. As a result, the cross section may be wrong for spectra with highly split squarks, when suR is too heavy. Would need to check to what extent this is an issue for the ATLAS pMSSM points, but the best fix would be to move to Pythia8 '''[WW will do a first  Pythia8 interface]'''  

 1. Still gluino and squark cross sections: do we have any points for which no K factors are computed because they fall outside the NLLfast validity? If so, they should be re-computed Prospino2. '''Q: How many not excluded points are concerned?'''

 1. Results to use: we will be comparing with ATLAS 8 TeV results, so in our primary results/plots we should only use 8 TeV data; constraints from available 13 TeV data should be discussed separately.

 1. Need detailed statistics (numbers) of what fraction of ATLAS-excluded points is excluded by SModelSv1.1 using 
   * 8 TeV UL
   * 8 TeV EM
   * 8 TeV UL+EM+fastlim
   * all 8 TeV ATLAS results
   * all 8 TeV ATLAS+CMS results
   * all 8+13 TeV ATLAS+CMS results

 1. detailed statistics (numbers) of what fraction of ATLAS-excluded points is excluded by SModelSv1.1 8 TeV results for the following subsets
   * gluino below 1.3 TeV
   * any 1st/2nd gen squark below 700 GeV
   * stop1 below 700 GeV
   * sbottom1 below 700 GeV
 The best would be a bar plot like the [[https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/CombinedSummaryPlots/SUSY/ATLAS_SUSY_PMSSM/ATLAS_SUSY_PMSSM.png|ATLAS pMSSM summary plot]], but that will be a lot of work. 

 1. We would very much need TGQ results for different gluino and squark masses, e.g. for ATLAS-SUSY-2013-02 (2-6 jets + MET) or CMS-SUS-13-012 (jet multiplicity + HTmiss). 

----------

=== pMSSM scan ===

Database issues:
 * correct "superseded by" field so it is set only when the results that supersedes is actually available in the DB
 * move other "superseded by" cases to comment field
 * don't use superseded analyses

Scan itself
 * get missing topologies right, summing over j=u,d,c,s,g and l=e,mu
 * list xsections for topos outside mass grid 
 * list xsections for long decay chains and asymmetric branches 
 * don't use superseded analyses

Interpretation:
 * Plot excluded and not-excluded points in different mass planes, first using ATLAS analyses only
 * 1D histograms of (fraction of) excluded points as function of different particle masses, separately for bino and higgsino cases; visualise improvement from ATLAS to ATLAS+CMS for instance by full and dashed histograms
 * 1D histograms of (fraction of) excluded points as function of different particle masses, visualising 
 * 2D histograms of fraction of excluded points
 * histogram of which analyses should exclude points not excluded by SModelS
 * analyse and classify why not-excluded point are not excluded:
   * outside mass grid
   * complicated decay chain (not an SMS)
   * mixed decays/asymmetric branches dominate
   * ...
 * discuss coverage 

SK: a first though about how to analyse points that are not excluded by SModelS: see what search should exclude the point; for all points for which stop search should be sensitive do histogram of stop branding ratios; for points for which gluino search (T1qqqq, T1bbbb ...) should be sensitive, histogram gluino branching ratios and so on

Idea from AL: make list of PID and sigma(#Int>1) 
 
Preliminary conclusions about scenarios that get missed by SModelS

 * Light gluinos (400 GeV - 1 TeV) 
     * long cascades: 2 or more steps
     * gluino decays into neutralino 2,3,4 or chargino1
     * gluino decays via very light squarkR `[[[q],[q]],[[q],[q]]]` and `[[[q]],[[q],[q]]]` topologies

 * Light stops (and/or sbottoms) below ~600 GeV
     * small mu in bino LSP case gives rather compressed neutrino spectrum; the stop decays with large BR into top + neutralino 2,3 which decays further into Z (often off-shell) + neutralino1
     * found also points where the stop decays dominantly into an even lighter sbottom+W


=== non-SUSY showcase ===

 * ask Jori for UED scan (additional benefit: validation of LHE decomposition)

{{attachment:pmssm_sabine.jpg||width=1000}}


{{attachment:pmssm_plan.jpg||width=1000}}


{{attachment:smsstudies_future.jpg||width=1000}}
