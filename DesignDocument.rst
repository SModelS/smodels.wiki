= Design document =

== Design patterns ==

=== Repeating structures ===

... code samples, snippets ...


== Domain model ==


== Exception handling ==

The current code features little exception handling and there seems to be no pattern behind it. Maybe the implementation of runtime exceptions could reduce duplicated code.


== Logging ==

[[http://docs.python.org/2/library/logging.html]]

Use log levels according to these specifications:

 * '''DEBUG''': for development purposes, output is usually disabled
 * '''INFO''': general information on program events (especially if they're computationally intensive)
 * '''WARNING''': important notice but not an '''ERROR''', e.g. wrong input data format
 * '''ERROR''': program error, that does not cause the program to halt , e.g. when an exception is thrown, I/O error
 * '''CRITICAL''': something really bad happens and the program cannot continue, e.g. no remaining space on hard drive
 
Use `log` as default name for logger object.

Example:

{{{#!highlight python
import logging
logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)

log.info('Start reading database')
# read database here
records = {'john': 55, 'tom': 66}
log.debug('Records: %s', records)
log.info('Updating records ...')
# update records here
log.info('Finish updating records')
}}}
