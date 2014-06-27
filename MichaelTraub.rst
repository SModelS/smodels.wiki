#acl +DeveloperGroup:read,write,revert -All:write,read Default 

= Michael Traub =

== TODO ==

 * in info.txt: add units to sqrts and lumi:
  * sqrts: 8.0 TeV
  * lumi: 19.5 fb-1
  * make it case insensitive and fault tolerant
 * in info.txt: add a field that defines the units of the upper limit histograms:
  * upperlimits_units: fb
 * Is it already possible to have comments in the info.txt file? E.g.
  * exclusions: T6ttHHD175 300 511 535 # exclusion limits, in GeV ....
  * If not, please implement. Within the framework, comments should simply be ignored.
 * Add a flag in convert.py: If set to True, then add a comment to every line in info.txt, explaining what this field is all about. In case a field is supplied more than once, add the comment only in the first appearance of this field.



== Done ==
 * dummy entry
