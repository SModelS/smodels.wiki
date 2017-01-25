#acl +DeveloperGroup:read,write,revert -All:write,read Default
<<LockedPage()>>


= Software testing =

||<#000000>||
||<#00FF00> ''Some parts need further discussion. They are marked with a box like this one.''||
||<#000000>||

||<#000000>||
||<#AAFFAA> How is the code tested at this point? Who will be notified about bugs when they're discovered? (WM).||
||<#FFCCFF> Currently there are these simple hand-made tests in ./regression, but nobody is notified, and they are not used by anyone but me (WW).||
||<#FFCCFF> Also, a migration from these hand-made tests to a standard solution should be envisaged. So on summary: there is much room for improvement here, suggestions are welcome (WW). ||
||<#AAFFAA> Unit tests have been implemented successfully (WM).||
||<#000000>||



== Unit testing ==

||<#000000>||
||<#AAFFAA> If necessary, we could apply ''test driven development'' (TDD). Although the development time seems to rise in this process, it allows others to make changes in the code while maintaining overall integrity (WM).||
||<#FFCCFF> Yes, I very much want to go in that direction. Currently we have these simple regression test scripts (see above), but there's much room for improvement (WW). ||
||<#AAFFAA> The regression tests are not an ideal application for unit tests. Unit tests should test the functionality of single methods. In TDD tests should be written BEFORE implementing a new method and existing tests should be altered BEFORE altering an existing method. Unfortunately this cannot be applied to legacy code that easily. Therefore it should be limited to new code (WM).||
||<#000000>||

[[http://docs.python.org/2/library/unittest.html]]


=== How unit tests work ===

In ''test driven development'' (TDD) each method in a class should be testes by unit tests in a ''test suite''. These test suites are then run by a ''test runner''. In the test suites you perform different operations with the method, which should be tested. At the end of each test you check if the results are intended by calling an [[http://docs.python.org/2/library/unittest.html#assert-methods|assert method]]. Unit tests are usually placed in a separate package often called ` test `.

=== Why unit tests? ===

Unit tests should be written by the developer, who wrote the corresponding methods. For example, if someone else makes changes to these methods, the tests should still be intact. This can be checked easily just by running the automated test. If these changed methods are used in various locations in the code, it can be rather difficult to check the integrity by hand. Unit tests can produce relief in this case, when used appropriately.

=== Test driven development (TDD) ===

 ''"Test-driven development (TDD) is a software development process that relies on the repetition of a very short development cycle: first the developer writes an (initially failing) automated test case that defines a desired improvement or new function, then produces the minimum amount of code to pass that test, and finally refactors the new code to acceptable standards."''
   [[http://en.wikipedia.org/wiki/Test-driven_development]]


=== Basic example ===

{{{#!highlight python
import random
import unittest

class TestSequenceFunctions(unittest.TestCase):

    def setUp(self):
        self.seq = range(10)

    def tearDown(self):
        pass

    def testShuffle(self):
        # make sure the shuffled sequence does not lose any elements
        random.shuffle(self.seq)
        self.seq.sort()
        self.assertEqual(self.seq, range(10))

        # should raise an exception for an immutable sequence
        self.assertRaises(TypeError, random.shuffle, (1,2,3))

    def testChoice(self):
        element = random.choice(self.seq)
        self.assertTrue(element in self.seq)

    def testChoice(self):
        with self.assertRaises(ValueError):
            random.sample(self.seq, 20)
        for element in random.sample(self.seq, 5):
            self.assertTrue(element in self.seq)

if __name__ == '__main__':
    unittest.main()
}}}

 * A class derived from ` unittest.TestCase ` like ` TestSequenceFunctions ` in the example above is called a test case. It is the smallest testable unit.
 * A test case can contain several test methods like ` testShuffle()`, ` testChoice() ` or ` testChoice() ` in the example above.
 * Before each test method ` setUp() ` is called. You can override it to prepare objects or variables, which are used in the test methods below.
 * After each test method ` tearDown() ` is called. You can override it to close resources in here or revert changes made to the file system during test methods.
 * `setUp() ` and ` tearDown() ` do not have to be implemented.
