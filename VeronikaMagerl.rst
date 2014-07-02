#acl +DeveloperGroup:read,write,revert -All:write,read Default
= Veronika Magerl =
Concerning the refactoring:

{{https://lh3.googleusercontent.com/-gZFU46CfaJk/U19teis7ErI/AAAAAAAACM8/E4sV-tr--wI/w1510-h903-no/IMAG0166.jpg||height="530",width="768"}}

'''TODO List:'''

 * rename "run" to "analysisGroup"
 * databaseBrowser.verbosity="blah" check that something sensible is supplied
 * port the old validation code (see Andre's email) to the new framework. Produce the validation plots.
 * go through database: change empty constraint-lines to unconstrained.
 * The "full" afs database comes with a version file. Make sure this version file gets copied
   also for releases, and set to the name of the release.
 * rename SUSY_xx_yyyy -> ATLAS_SUSY_xx_yyyy, SUSxxyyy -> CMS_SUS_xx_yyy
 * rename 8TeV -> CMS8TeV, 2012 -> CMS2012, etc. Make sure smodels also knows of the new runs.
 * make exampleDatabaseBrowser.py work again.
 * add the category information to the official databases.
 * write a script (in full analogy to the script smodels-tools/bin/smsDictionary.py) that produces
   the wiki page ListOfAnalyses automatically.
 * Please restrict the maximum line length in the source code to 80 characters. Please adapt e.g. databaseBrowser.py
  . and experimentalObjects.py
 * Check if SUS12006COMB really has the best results. Anyhow, copy only the best results of SUS12006xxx,
  . when creating a clean copy of the database.
 * in smodels-tools/moretools/dictionaries.py: the file name tells me how you solve a problem, but not what problem the code solves.
  . Please name your modules according to what they do, not how they do it. In the case of dictionaries.py, split up the code: the part that has to do with sparticle names, move it to sparticleNames.py. The part that has to do with analysis names, move to analysisNames.py.
 * xsecComputer.addXSecToFile: add an overwrite flag, defaulting to False. Implement the overwrite mode
  . and the non-overwrite (=ignore if already exists). Before you code this, reconnect with Andre to see if he hasnt already started on this.
 * all the summaryplots functionality that is already covered by "smodels/experiment", remove from summaryplots.
  . Summaryplots code should be based on smodels/experiment wherever it makes sense.
 * Look through the 2011 analyses, and describe the results in terms of constraints and conditions. Add the info to the database.
 * Write unit tests for the slhaDecomposer, lheDecomposer, lheReader, smsResults, clusterTools, particleNames, theoryPrediction.
 * Migrate http://smodels.hephy.at/online/diagram.py to use your interface, i.e. the database browser.

'''Done:'''

 * write an slhaChecker tool. Before you start, check back with Uschi, she might have started this already.
  . For the time being lets only check that the LSP is what we think it is.
 * use git-python in smsHelpers.databaseVersion() to obtain the git tag name for the database used
 * mark all analyses listed in ListOfAnalyses as "checked" (checked by: VM)
 * in smodels-database/.gitignore dont ignore per default (first line: *). Be more explicit in your ignores.
 * all your summaryplots code that has to do with getting access to the smodels-database,
  . migrate to smodels-tools. Also, scripts like "copy-database.py", "list_analyses.py", etc, move from smodels to smodels-tools.
 * Introduce filtering in copy-database.py: not all lines of the info.txt files are to be copied. We discussed
  . in emails which lines should remain, and which shouldnt.
 * checkout latest develop branch of smodels, checkout master branch of smodels-tools
 * can you please create a clean copy of the current database, and tag it, or put it in a separate branch?
  . (pls ask Wolfi about whats the best solution, tagging or branching)
 * add https://twiki.cern.ch/twiki/bin/view/CMSPublic/PhysicsResultsSUS13018 to our database. If we only have expected limits, put an  empty Dict dictionary in the sms.py file.
 * databaseBrowser.py 4 spaces indentation, not 2. log -> logger, ...
 * rename checkoutDatabase to checkDatabase.
 * In SUS13019: why is the M in prettyname 'escaped': "prettyname: \M_{T2}"? Shouldnt it be "prettyname: M_{T2}"?
 * Now base your remaining summaryplots code on smodels-tools. I.e. summaryplots should need smodels-tools in order to work.
 * In smodels-tools/bin create a simple example that uses your code to access the database in an extended fashion.

 * implement the isPublished() feature, asking if arxiv and publication are empty strings.
 * in  smsResults: getURL, getPAS, getExperiment, getJournal, getLumi,   getComment are deprecated. Show me how I can have the same functionality  with your Analysis and Topology objects.
  .
  . =>  At the moment it's databaseBrowser.Analysis('ana', 'run').getPAS  (.getLumi / .getURL / getRun /...) where 'run' can be specified or not.  Per default for each analysis the "newest" run will be taken (but I  think with the renaming in the database this has become obsolet cause  there are no ambiguities any more). You'll get None if the requested is  not in the info.txt.

 * start using properties in databaseBrowser, Analysis, et al:http://stackoverflow.com/questions/17330160/python-how-does-the-property-decorator-work

 * add the "category" information in experimentalObjects.

 * in smodels-tools.!ExpTopolgy also add a .constraint property to the object.
