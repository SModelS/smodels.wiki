## page was renamed from SModelsFestIII
# acl +DeveloperGroup:read,write,revert -All:write Default

= SModelS Fest IV =
'''May 9 - 13, 2016, Vienna'''

'''Participants''': Federico, Suchita, Wolfgang, Andre, Uschi, Jory, Jan

'''Venue''':

 * We will meet at [[ https://goo.gl/maps/3EHbc8gpfrs | Wohllebengasse 12-14, second floor, 2A03 ]]. The easiest way to reach our place is to arrive at the metro station "Karlsplatz",
and then walk from there past the Karlskirche. When you arrive at Wohllebengasse 12-14, ring at "hephy". If nobody opens, call Suchita.
 * Wolfgang W's phone number is +43 650 3376466, Suchi's is  +43 660 7210884.
 * Please make sure you have an eduroam account.

'''Social events''':

 * The institute invites you for dinner together on thursday, May 12th, at the Donauturm at 18:30 (Reserved for seven people!)
 * Suchita invites all of us over to her place on on saturday, May 14th, at 18:00. Pizza is on you, we buy them nextdoor. Drinks are on Suchita. We meet at 18:00. The address is: [[https://goo.gl/cqbPkr | Margaretenstraße 70, Building 3, Flat 11]]
 * Wolfgang W would like to invite you for dinner on tuesday, May 10th, [[ https://goo.gl/maps/cozfULKjRSs | Margaretenstraße 2-4 / 9 ]]. We meet at 20:00. Ring at "UNS" (bottommost doorbell)
 * Of course, also ex-smodels members are invited to our social events.

'''Topics''':
 * SModelS v1.1: What do we release, and when? 
  * Does support for HSCP go into v1.1 or v1.2?
  * Will Likelihoods and chi2 values make it into v1.1?
  * xml printing facility?
  * What is missing for release? (database, manual, physics scenario,...)
 * Database: what do we release? 
  * The binary database (light version or full version?) or text database? 
  * How much transparency?
  * What about fastlim results?
  * Checkmate?
  * What about homegrown results?
  * What about the GUI?
  * Include the hepdata version number in smodels-database?
 * Publication for v1.1: which physics scenario? ATLAS pMSSM points?
 * Interpolation: regular grid versus irregular grid?
 * What more?
 * Ideas/projects for version v1.2:
  * Particle class
  * Flexibility for new constraints (HSCP, R-Parity violation, resonances?)
  * More complex likelihoods with 1-sigma bands on upper limits?
 * Clean up of the SModelS twiki and creation of online database
 * How to deal with unit tests (.py versus .ipynb)

See you soon in Vienna!

'''TODO''':
 * Check GUI technologies (WW)
 * XML output - work without XMLJSON? (JS)
 * Txt(python) + XML output (JS,WW,AL)
 * Keep track of slow-points (JS)
 * 'Advertise' SModelS within CMS (JS,WW)
 * 'Advertise' SModelS within ATLAS (SuK,JS)
 * Python environment to load externally the database (WW,JS)
 * Truncate the numbers in database (WW) 
 * add and validate 13 TeV results, ideally one from ATLAS, one from CMS (SuK)
 * Check if 'old' hepdata links still work with new hepdata system (WW)
 * Extend the xsec computer unit test to 13 TeV (WW)
 * Compute the chi2 from efficiency map (JS)
 * Study the likelihood reconstruction with systematic errors (WW,AL,JS)
 * Check database (WW)
 * Understand error(nb) better, i.e. ist that considered to be Gaussian or log-normal or sth else (WW)

'''Agenda''':
Valid for 9 - 13 May 2016
 * Tuesday
  * morning: discussion of likelihoods
  * afternoon: overall status report (with Sabine)
 * Wednesday
  * morning: creation of efficiency maps
  * afternoon: what goes into SModelS v1.1 (code)
 * Thursday
  * morning: what goes into the database v1.1?
  * afternoon: HSCP
 * Friday
  * morning: physics case
  * afternoon: v1.2
 * Next week (16 - 20 May 2016) -- still free, no planned activities (we will work until Tuesday including Monday which is a public holiday in Austria)
