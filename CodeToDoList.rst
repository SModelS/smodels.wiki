#format rst

**Code to do list**: for structural (non-essential) code changes

* eltostr must become obsolete, it's part of BElement, EElement, etc.

* Modules (Theory, Experiment) are capitalised, Units (classes, namespaces) are CamelCased, like PhysicsUnit, TopologyBuilder. memberMethods and membervariables are lower case or camelcase, starting with a lowercase letter. ordinaryvariables are lower case

* TopologyBuilder should be the unit that knows how to e.g. create a GTop from an SMSEvent and then I have started another unit called SMSDataObjects, that's the one that should contain EAnalysis, GTop, et al, the remaining globals will reside with the code that uses these globals

* Replace SMSxsec dictionary output by class. the user should say something like "result-object, whats the cross section for sbottom-sbottom production, NLO, 8 TeV' in the form of a member function like  <obj>.getXSection ( (100005,-100005), order="NLO", sqrts=8*TeV )

* you can try and further split up the functionality in SMSmethods. some of the functionality can go to the data objects that will make it simpler e.g. in some part of TopologyBuilder you try to get the moms of the event, and where they are in the list this is all functionality that should go to SMSEvents an SMSEvent should know about her moms

* More robust error handling. The code should not proceed if the input file can not be opened or if it does not contain branching ratios

* Move LHE reader to distinct unit, element = list[i]

* Include printing methods

* Switch to 2-space indentation

* SMSDecomp.LHEdecomp should become a matter of 5 lines of code, SMSmethods.getNextEvent should become redundant

* dictionaries can always be updated using the brackets operator dic[key]=value

* Have a class that represents a list of topologies. This class should also know how to add a topology to itself, i.e.   SMSmethods.AddToList_ should be part of this class

* Access last element of an array by simply array[-1]. The last two elements by array[-2:]

* Remove classes from SMSmethods (remove SMSmethods altogether?)

* More meaningful classes/methods names

* Trim Add methods?

.. ############################################################################

.. _AddToList: ../AddToList

