'''Code to do list''': for structural (non-essential) code changes
 * More robust error handling. The code should not proceed if the input file can not be opened or if it does not contain branching ratios
 * Move LHE reader to distinct unit, element = list[i]
 * Include printing methods
 * Switch to 2-space indentation
 * SMSDecomp.LHEdecomp should become a matter of 5 lines of code, SMSmethods.getNextEvent should become redundant
 * dictionaries can always be updated using the brackets operator dic[key]=value
 * Have a class that represents a list of topologies. This class should also know how to add a topology to itself, i.e.   SMSmethods.AddToList should be part of this class
 * Access last element of an array by simply array[-1]. The last two elements by array[-2:]
 * Remove classes from SMSmethods (remove SMSmethods altogether?)
 * More meaningful classes/methods names
 * Trim Add methods?
