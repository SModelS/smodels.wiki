== Refactoring To Do List ==

  * Rewrite all LHEDecomposer related methods according to the new format
    * Allow for the option of reading cross-sections from the LHE file itself (remove cross-section dictionary requirement). It will require doing the decomposition twice? (one for 8 TeV and one for 7 TeV?)

  * Clean up Experiment methods written by UnD and WW (remove obsolete methods)

  * Fix formatting issues: import position, indentation, variable names...

  * Replace prints by logging

  * Include (hash?)ID for elements to avoid combining the weight for the same element twice (in the case of compression).
    Can probably be easily implemented through .combineWith method

  * Replace copy.deepcopy by object-owned method (improves performance?)
