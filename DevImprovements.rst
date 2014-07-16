## page was renamed from DevImprovenents
#acl +DeveloperGroup:read,write,revert -All:write,read Default 
<<ManualPage()>>

This page contains suggestions/brain storming section for the develop version. 
== TODO ==
 * Make the branch ordering in Elements proper. I get Element is: {{{[[[ta+],[ta-]],[[ta+],[nu]]]}}} and Element is: {{{[[[ta+],[ta-]],[[nu],[ta+]]]}}} as two distinct elements. They are the same thing. 
 * Add units to cross-sections in the SLHA XSEC block. 
 * Format the onscreen output to Exp format. 
 * Accommodate stop -> charm + neutralino results by redefining particle dictionary for jets. 
 * {{{smodels.experiment.smsInterpolation:}}} error messages should be removed. They appear only for no extrapolation type of error, which is a bit misleading. What happens to other types of errors? e.g. masses out of range?
 * Give an option of extending ptcl_dic in parameters.in, or bring it up on higher level.
 * SUSYHIT file handling? Do we want to provide with a routine to break-up stop -> f fbar neutralino results?
== Done ==
 * Format XSEC block output to %16.8E from %f. (IO_ref branch modified)
