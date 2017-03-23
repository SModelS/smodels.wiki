#acl Known:read,write,revert

= Nicki's todo list =

== TODO ==
 * Discuss CMS paper to Wolfgang: https://arxiv.org/pdf/1301.2175.pdf
 * Add Moriond results
 * Compile convert.py for 16-019 and 16-016.

== Issues ==
 * 16-016 will not compile, does not continue after first 'extended efficiencyMap3D' but gives no error message and doesn't terminate. 
 * Trouble compiling 16-019 convert.py. Getting the following error message after first 'extended efficiencyMap3D' 'Traceback (most recent call last):
  File "convert.py", line 132, in <module>
    databaseCreator.create()
  File "/home/nickson/git/smodels-utils/smodels_utils/dataPreparation/databaseCreation.py", line 265, in create
    exclusions[getattr(region, self.txNameField)]\
AttributeError: 'KinematicRegion' object has no attribute 'txName'' 

== Done ==
 * Analyses completely validated. Analyses with offshell and onshell constraints: 16-015, 16-014, 15-002, 16-024. Analyses with only onshell constraints: 16-022.
 * Negative mass data for CMS-PAS-SUS-16-015
 * CMS-SUS-PAS-15-002 is indeed CMS-PAS-SUS-15-002 see http://cms-results.web.cern.ch/cms-results/public-results/preliminary-results/SUS-15-002/index.html corrected in database.
