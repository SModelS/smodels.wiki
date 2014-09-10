#acl +DeveloperGroup:read,write,revert -All:write,read Default
= Veronika Magerl =
(doing my masterthesis since October 2013, [[FemTech|Fem-Tech]] since July 2014)

Concerning the refactoring:

{{https://lh3.googleusercontent.com/-gZFU46CfaJk/U19teis7ErI/AAAAAAAACM8/E4sV-tr--wI/w1510-h903-no/IMAG0166.jpg||height="530",width="768"}}

'''TODO List:'''

 * rework databaseBrowser.py and experimentalResults.py to simplify the relation between axes and extended topologies (also find better name for 'condition')
 * In experimentalResults.expectedUpperLimitDicts: Make sure a result is about one single result,

i.e. referring to one histogram. No dictionaries of x values.  This also applies to .selectExclusionLine(). There should be no x value, because an ExpResult is one result. Then the expResult can have "siblings", And the results or the browser should know about the siblings, i.e. which results belong together.

 * Write unit tests for the database browser, based on the small database in smodels/validation/database
 * Check if SUS12006COMB really has the best results. Anyhow, copy only the best results of SUS12006xxx,
  . when creating a clean copy of the database.
 * xsecComputer.addXSecToFile: add an overwrite flag, defaulting to False. Implement the overwrite mode
  . and the non-overwrite (=ignore if already exists). FIXME do we still need this?
 * all the summaryplots functionality that is already covered by "smodels/experiment", remove from summaryplots.
 * Migrate http://smodels.hephy.at/online/diagram.py to use your interface, i.e. the database browser.

'''Done:'''

 * write a script (in full analogy to the script smodels-tools/bin/smsDictionary.py) that produces
  . the wiki page ListOfAnalyses automatically.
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

 * databaseBrowser.verbosity="blah" check that something sensible is supplied

 * make exampleDatabaseBrowser.py work again.

 * Please restrict the maximum line length in the source code to 80 characters. Please adapt e.g. databaseBrowser.py and experimentalObjects.py

 * in smodels-tools/moretools/dictionaries.py: the file name tells me  how you solve a problem, but not what problem the code solves.
 . Please  name your modules according to what they do, not how they do it. In the  case of dictionaries.py, split up the code: the part that has to do  with sparticle names, move it to sparticleNames.py. The part that has to  do with analysis names, move to analysisNames.py

 * add the condition information to !ExpResult

 * remove copyDatabase.py, rename cleanCopyDatabase.py to copyDatabase.py.

 * adapt database for usage of units (sqrts, lumi), make sure smodels knows this

 * In the database public version, do not give away the contact persons names from CMS

 * The "full" afs database comes with a version file. Make sure this version file gets copied
 . also for releases, and set to the name of the release.
 * port the old validation code (see Andre's email) to the new  framework. Produce the validation plots. Start validating the database,  connect with Suchi for this
 * add the category information to the official databases.
