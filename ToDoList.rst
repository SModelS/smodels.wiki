People:

 * SuK - Suchita (theory)
 * AL - Andre (theory)
 * SK - Sabine (theory)
 * UND - Ursula und Doris (experiment)
 * WW - Wolfgang (experiment)


What do we need for our random scan to work?

 * Finish the cross section code (SuK)
 * Remove the pdg id queries from the topology matching code (UND) 
 * Check the matching code between Andre's decomposition and CMS topology names (UND,WW)
 * Implement the third generation results in SMSanalyses.py (SuK,UND)
 * Write the facilities needed to be able to describe the results in Grenoble language, in the SMS database (WW)
 * We need code that helps us dealing with the combinatorics (AL)

Suggestions Andre skype meeting 2 Apr:
 * Keep a dictionary for the translation like T1 = this Andre topology and this Andre element (do a wiki page?) look up the example sent by Andre
 * Put up the CMS topology column first
 * The current code misses a function which should go to the specific plot and get the result for a specific combination of mx, my; dummy function present in SMSmain.py, SMSmethods.GetPlotsLimit -- can Wolfgang do this? 
 * Class Eanalysis in SMSmethods.py (see newest svn) -- a new variable called masscompr - defined the mass compression level; this needs to be defined depending on the analysis. 
 * Set up a proposal for DESY talk 

Analysis implementation issues: 
 * Interpolation in case of intermediate mass scales (such as chargino->slepton->LSP)
 * Equal mass not completely sorted - the original problem of combining masses still exists, but now at the analysis (right now the result is order dependent)

Done:
 * Make sure UND know how to access the results (WW,UND)
 * Why does SMSanalyses talk about "analyses", not about "results"? (AL) -> By "analyses" I strictly mean a list of results (aka plots) with a common global topology. Each "result" in this list should have a one-to-one correspondence to a plot (see updated syntax in SMSanalyses.py)
