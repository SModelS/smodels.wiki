#acl +DeveloperGroup:read,write,revert -All:write,read Default 
<<LockedPage()>>

= Known issues with external tools =

== pythia6 ==

 * '''Issue:''' In case of a very heavy ~uR, the cross section computations for the other squarks can be quite wrong, since the phase space is initialized for all squarks using the ~uR mass.
  '''Workaround:''' Use pythia8.
