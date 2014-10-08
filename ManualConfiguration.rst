#acl +DeveloperGroup:read,write,revert -All:write,read Default 
<<ManualPage()>>

== Configuration of SModelS ==

There are two fundamentally different ways to use SModelS. 
First, you can use SModelS just like an application, in that case runSModelS is run.
Alternatively, SModelS can be used as a library, in which case the user has more control
over what SModelS is and is not doing. 
The following two sections describe in greater detail the two different ways of making use
of smodels

=== The SModelS application ===

From the runSModelS.py help:

{{{
usage: runSModelS.py [-h] -f FILENAME [-p PARAMETERFILE] [-o OUTPUTFILE]

optional arguments:
  -h, --help            show this help message and exit
  -f FILENAME, --filename FILENAME
                        name of SLHA or LHE input file, necessary input
  -p PARAMETERFILE, --parameterfile PARAMETERFILE
                        name of parameter file, optional argument, if not set,
                        use all parameters from etc/parameters_default.ini.
                        For directory names, "$HOME" can be used for the user
                        home directory.
  -o OUTPUTFILE, --outputfile OUTPUTFILE
                        name of output file, optional argument, default is:
                        ./summary.txt
}}}



=== SModelS as a library ===
