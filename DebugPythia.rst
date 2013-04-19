[[attachment:andrePT4_var.slha]]

 * Fraction of events that fail fragmentation cuts: pythia >= 6.4.24: 0.97380
 * Fraction of events that fail fragmentation cuts: pythia  < 6.4.24: 0.00418

|| ||6.4.22 ||6.4.23 ||6.4.24 ||6.4.25 ||6.4.26 ||6.4.27 ||
|| events failing frag cut || 0.00418 || 0.00418 || 0.97380 ||  0.97380  || 0.97368 || 0.97368 ||
|| events || 10k || 10k || 10k || 10k || 10k || 10k ||
|| # LSPs || 20k || 20k || 20k || 20k || 20k || 20k ||
|| # e's || 7496 ||     ||     ||     ||     || 4513 ||
|| # b's || 35523||     ||     ||     ||     || 12 ||
|| ~g~g prod || 880 || || || || || 0 ||
|| ~qi_L + ~qj_L || 716 || || || || || 2176 ||
|| ~qj_L + ~g || 2614 || || || || || 0 ||



b masses are always at 4.8.

This problem is solved. Pythia needs a slha file with consistant BR and mass spectrum. The attached file above does not have it. We actually suspect pythia < 6.4.24 has a bug somewhere. For v. >=6.2.24 things seem to be ok.
