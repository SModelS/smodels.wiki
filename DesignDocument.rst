= Design document =

<<TableOfContents()>>


== Design patterns ==

=== Factory pattern ===

Further reading:

  http://ginstrom.com/scribbles/2007/10/08/design-patterns-python-style/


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
Yes: if not users:
         print 'no users'

     if foo == 0:
         self.handle_zero()

     if i % 10 == 0:
         self.handle_multiple_of_ten()
No:  if len(users) == 0:
         print 'no users'

     if foo is not None and not foo:
         self.handle_zero()

     if not i % 10:
         self.handle_multiple_of_ten()
}}}

== Domain model ==
== Exception handling ==
The current code features little exception handling and there seems to be no pattern behind it. Maybe the implementation of runtime exceptions could reduce duplicated code.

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
