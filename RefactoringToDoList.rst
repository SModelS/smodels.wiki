#acl +DeveloperGroup:read,write,revert -All:write,read Default
<<LockedPage()>>


== Refactoring To Do List ==

  * Rewrite all LHEDecomposer related methods according to the new format
    * Allow for the option of reading cross-sections from the LHE file itself (remove cross-section dictionary requirement). It will require doing the decomposition twice? (one for 8 TeV and one for 7 TeV?)
    * Remove cross-section calculator if input is a LHE file. Cross-sections can be obtained directly from LHE file!
    * Keep cross-section calculator only for SLHA file input without a XSECTION block.
    * Add option to include k-factors if LHE input file is LO and SUSY?

  * Clean up Experiment methods written by UnD and WW (remove obsolete methods)

  * Fix formatting issues: import position, indentation, variable names...

  * Replace prints by logging

  * Include (hash?)ID for elements to avoid combining the weight for the same element twice (in the case of compression).
    Can probably be easily implemented through .combineWith method

  * Replace copy.deepcopy by object-owned method (improves performance?)
