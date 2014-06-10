#acl Known:read,write,revert All:read
<<LockedPage()>>

= Design document =

<<TableOfContents()>>


== Design patterns ==

=== Factory method pattern ===

Using this pattern should reduce code and add a general repeating structure throughout the framework.

Further reading:

  http://ginstrom.com/scribbles/2007/10/08/design-patterns-python-style/

=== Proxy pattern ===

This can be used in multiple occasions throughout the code. It's main purpose is to force lazy evaluation and thus reduce overhead.

{{{#!highlight python
class Image(object):
    def __init__(self, filename):
        self._filename = filename
        self._loaded = False

    def load(self):
        print("loading {}".format(self._filename))
        self._loaded = True

    def display(self):
        if not self._loaded:
            self.load()
        print("displaying {}".format(self._filename))
}}}

== Repeating structures ==

=== Managed attributes ===


If complex calculations are performed when setting or getting an object's attribute (instantiated class variable), don't do this directly! Don't use getters or setters either. Use properties instead. Here's an example:

{{{#!highlight python
class Contact(object):

    def __init__(self, first_name=None, last_name=None,
                 display_name=None, email=None):
        self.first_name = first_name
        self.last_name = last_name
        self.display_name = display_name
        self.email = email

    def print_info(self):
        print self.display_name, "<" + self.email + ">"

    def set_email(self, value):
        if '@' not in value:
            raise Exception("This doesn't look like an email address.")
        self._email = value

    def get_email(self):
        return self._email

    email = property(get_email, set_email)
}}}

The latter applies to setting and getting attributes. Read-only properties should be created with the ` @property ` decorator:

{{{#!highlight python
import math

class Square(object):
    """A square with two properties: a writable area and a read-only perimeter.

    To use:
    >>> sq = Square(3)
    >>> sq.area
    9
    >>> sq.perimeter
    12
    >>> sq.area = 16
    >>> sq.side
    4
    >>> sq.perimeter
    16
    """

    def __init__(self, side):
        self.side = side

    def __get_area(self):
        """Calculates the 'area' property."""
        return self.side ** 2

    def ___get_area(self):
        """Indirect accessor for 'area' property."""
        return self.__get_area()

    def __set_area(self, area):
        """Sets the 'area' property."""
        self.side = math.sqrt(area)

    def ___set_area(self, area):
        """Indirect setter for 'area' property."""
        self.__set_area(area)

    area = property(___get_area, ___set_area,
                    doc="""Gets or sets the area of the square.""")

    @property
    def perimeter(self):
        return self.side * 4
}}}

Client code does not have to be changed at all. Properties serve as a kind of wrapper for attributes.

||<#AAFFAA> '''Important:''' Properties only work with new style classes, meaning you have to derive your classes from ` object`.||

||<#FFAAAA> '''Warning:''' Inheritance with properties can be non-obvious if the property itself is not overridden.||


Further reading:

  http://google-styleguide.googlecode.com/svn/trunk/pyguide.html

=== Boolean evaluations ===

{{{#!highlight python
Yes: if not users: pass
No:  if len(users) == 0: pass

Yes: if foo == 0: pass
No:  if foo is not None and not foo: pass

Yes: if i % 10 == 0: pass
No:  if not i % 10: pass
}}}

== Domain model ==

A domain model should be created in order to get an overview of the framework. This has to be done together with the [[Requirements]].

== Exception handling ==

The current code features little exception handling and there seems to be no pattern behind it. Maybe the implementation of runtime exceptions could reduce duplicated code.

=== Catching exceptions ===

What I've seen so far and you should NOT do, if you're not absolutely sure about this:

{{{#!highlight python
try:
    # do something
except:
    # do something else
}}}

Also catching the base exception class ` Exception ` is not a good practice either:

{{{#!highlight python
try:
    # do something
except Exception:
    # do something else
}}}

It's much better to catch an exception, that will most likely be thrown. If you're accessing your own code, you should be aware of the exceptions that may be thrown anyway.

{{{#!highlight python
try:
    division = 1 / denominator
except ZeroDivisonError:
    # do something else
}}}

You can also catch multiple exceptions for one try-clause:

{{{#!highlight python
try:
    division = 1 / denominator
except ZeroDivisonError:
    # do something else
except TypeError:
    # this may happen if denominator is of type ` string`
}}}

You can append an optional `else`-clause, which has to be executed if there is no error in `try`:

{{{#!highlight python
try:
    f = open(arg, 'r')
except IOError:
    print 'cannot open', arg
else:
    print arg, 'has', len(f.readlines()), 'lines'
    f.close()
}}}

Then there's the `finally`-clause. It is used to clean up after the exception handling, e.g. closing resources:

{{{#!highlight python
try:
    f = open(arg, 'r')
    denominator = f.read(1)
    division = 1 / denominator
except SomeError:
    # do something
finally:
    f.close()
}}}

=== Throwing exceptions ===

You can also throw exceptions by yourself, to indicate wrong usage of your methods for instance:

{{{#!highlight python
def someFunction(argument):
    """argument should be of type str"""
    if not isinstance(argument, str):
        raise TypeError

>>> someFunction(1)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "<stdin>", line 4, in someFunction
TypeError
}}}

=== User-defined exceptions ===

Sometimes it can be useful to create your own exceptions to further specify the cause of a problem. Your exception class needs to inherit from `Exception`:

{{{#!highlight python
class MyError(Exception):
    pass
}}}

You can also pass arguments to exceptions to give more detail on how why the exception was thrown:

{{{#!highlight python
>>> raise IndexError("some message")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
IndexError: some message
}}}

Further reading:

  http://docs.python.org/2/tutorial/errors.html

== Logging ==

Using a logger can be very helpful in different scenarios:

 * Development process: Create debug output without having to clean up later on.
 * Productive version: Provide clean system state output in log files.

Use log levels according to these specifications:

 * '''DEBUG''': for development purposes, output is usually disabled
 * '''INFO''': general information on program events, confirms that something is working as intended
 * '''WARNING''': important notice but not an '''ERROR''', something unexpected has happened, may result in problems in the near future, but the program is continuing, e.g. wrong input data format, disk space low
 * '''ERROR''': program error, some action could not be performed, but it does not cause the program to halt , e.g. when an exception is thrown, I/O error
 * '''CRITICAL''': something really bad happens and the program cannot continue, e.g. no remaining space on hard drive

Use ` logger ` as default name for logger object.

=== Example ===
{{{#!highlight python
import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

logger.info('Start reading database')
# read database here
records = {'john': 55, 'tom': 66}
logger.debug('Records: %s', records)
logger.info('Updating records ...')
# update records here
logger.info('Finish updating records')
}}}

What this example does:

 * `logging.basicConfig(level=logging.INFO) ` sets the logging level to ` INFO `: only log messages with level ` INFO ` and higher (` WARNING `, ` ERROR `, ` CRITICAL `) are being displayed. If you want to display ` DEBUG ` messages as well, set ` level=logging.DEBUG `.
 * `logger = logging.getLogger(__name__) ` sets the name of the logger to the name of the current module. This is important, when you use loggers in multiple modules.
 * Output: ` severity:logger name:message `


Further reading:

  http://docs.python.org/2/library/logging.html

  http://docs.python.org/2/howto/logging.html#logging-basic-tutorial
