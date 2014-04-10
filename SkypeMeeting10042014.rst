== Skype meeting april 10th 2014 ==

People involved: Suchi, Wolfgang W, Andre, Ursula, Wolfgang M.


=== IO ===
 * Is there any possibility for simplifying the current (implemented by Uschi) IO interface?
 * What should be the IO structure for the refactored version?
 * Can we write an SLHA type block as an output? 
 * When in output there are more than one results for the same analysis:topology (but with different mother particle masses) there should be some indication of that. How do we want to do that?

Decisions taken:
 * Uschi and Suchi are finishing the IO interface for the 0.1 branch.
 * the slha checker should be transformed into an OO design, Uschi will do this with help Veronika and Wolfgang M, Suchi will check the physics. 
 * we will have a minimal configuration of the slha checker in simpleExample.py in '''develop'''.
 * Suchi will come up with a first proposal for putting smodels output into an SLHA block. Uschi will help with implementation.
 * Add an additional line concerning information on the masses when describe_topo is set to true. Masses are a part of topology description after all!

=== Cross-section handling ===
 * How do we handle the NLL and LO cross-sections? 
 * Can the user provide part of the cross-sections and let SModelS calculate the rest?

Decisions taken:
 * In the master branch we dont mix NLL with LO cross sections, we dont write e.g. electroweak LO cross sections as NLL cross sections into our SLHA files.
 * For the develop branch we '''do''' want to mix NLL and LO cross sections. We can write several orders in the SLHA file, but when reading xsecs from the SLHA file, we only read in the highest order. Suchi will also talk with Sabine about this.
 * Do not add cross-sections for any process with a cross-section BLOCK already present in the SLHA file (AL)

=== exceptions ===
 * what should we do with "strange" particle ids? Examples are susyhits 3000001 and 4000001 particles.

Decisions taken:
 * Ignore unknown (non R-parity conserving) decay patterns in the DECAY blocks (AL)

=== releases ===

 * tag and use current stable as "0.1"
 * develop branch will be "1.x" branch

=== Main steps missing in develop ===

 * Documentation (docstrings)
 * Error handling

=== HSCP? ===
 * why do we want to define the signatures, when the element with the particle masses already contains all information?


=== Finishing 1.0 ===
 * ensuring quality of docstring and log messages (WM)
 * experiment: only needed: limitGetter.getLimit(), smsAnalysis.load(), remove everything else (WM)
 * testing: run pioneer scan (fix something in the code before) (AL)
 * regression (integration) tests -> automated validation (WW)
 * compare exclusion curve with experimental values
 * IO implementation (SuK, UL)
 * SLHA checker (SuK, UL)
 * example scripts (AL, WW)
 * tutorial on Sphinx documentation (WM)
 * include (extend) efficiency map (maybe deliver after first release) (AL)
