Ideally, when a missing topology is given, one would like to know the intermediate particle IDs.
This was implemented in the developing version of SModelS but is not yet publicly available.
I am creating a patch that could be used with the public version of SModelS.


Example: currently the SModelS output for missing topologies is would look like this:

{{{#!sh
----------------------------------------------
Missing topology: [[[W]],[[jet],[t,t],[higgs]]] 
Weight: 3.30E-05 [pb]
}}}

It would be nice if that could have the additional information on intermediate particle IDs:
{{{#!sh
----------------------------------------------
Missing topology: [[[W]],[[jet],[t,t],[higgs]]] 
Weight: 3.30E-05 [pb]
Weights by pid: {(((1000001, 1000003), (1000021,), (1000024, 1000023), (1000022,)), ((1000024, 1000023), (1000022,))): 3.30E-05 [pb]}
Sum of individual weights by pid: 3.30E-05 [pb]
}}}
Furthermore, it is desirable to have xml output.

== TODO list ==
  * write a unit test
  * speed up process through carrying out pyslha only once
