#format rst

**Fixes needed about the implementation of analyses in the Database (FA)**

* Speed improvement 

  * No need to define Obs Events/Bkg/Bkg error for each topology and evaluate the UL each time: can be done once

  * Vertex checker each time even if the grid is always the same?

  * Check presence of input file before starting implementation

* More numbers given as input instead of only 3 in txt files inside orig folder ?

* Only one plane appears in the field "axes" in the EM.txt files (but data is there)

* Check if conditions are properly written at time of implementation

