#acl +DeveloperGroup:read,write,revert -All:write,read Default 
<<LockedPage()>>

= Known issues with external tools =

== pythia6 ==

 * '''Issue:''' In case of a very heavy ~uR, the cross section computations for the other squarks can be quite wrong, since the phase space is initialized for all squarks using the ~uR mass.
  '''Workaround:''' Use pythia8.

== susyhit ==

 * '''Issue:''' susyhit assumes free quarks, it does not take hadronization into account. As a result, the widths and thus lifetimes of sparticles can be quite off, in case of near-degenerate sparticles (i.e. when &Delta;m starts to become smaller than ~ 1 GeV). The same applies to SPheno.
