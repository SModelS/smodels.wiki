#acl +DeveloperGroup:read,write,revert -All:write,read Default 
{{http://smodels.hephy.at/images/lock.jpg}}

== Heavy Stable Charged Particles ==

(Developers' area)

=== Meta-stable Charginos ===
 * lifetime from hep-ph/9906270v2.pdf

{{attachment:9906270v2.png}}

 * simulated lifetimes (SPheno or susyhit):

{{attachment:Tau.png}}


=== SModelS Implementation of HCSP Analyses ===
==== (In collaboration with Jan Heisig and Loic Quertenmont) ====

 * Introduction of a final state class with information about the last BSM state in the cascade decay chain (charge, color, spin,...) 
 * Include decay width/lifetime in the decomposition 
 * Flag possible ill-defined scenarios (intermediate lifetimes) 
 * Include final state information in the analysis database (specify which type of final state the analysis assumes: MET, HSCP, ...)
