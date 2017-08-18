#format rst

Month Calendar macro
====================

 **|/!/| Since** MoinMoin_ **version 1.3.5** MonthCalendar_ **is a built-in macro.**

.. contents::

The Problem
-----------

MoinMoin_ is great for storing semantically linked stuff, but there was no easy way to access and browse calendar related data yet.

So if you want to use MoinMoinAsPim_ (Personal Information Manager), you need calendar access *and* calendar wiki integration (just calling a cgi web calendar is not enough for the Wiki way).

for documentation now look at `HelpOnMacros/MonthCalendar`_

Support area
------------

If you have questions, problems, bug reports, wishes, comments - put them here:

* **Is there a possibility to subscribe to a whole calendar?** I define a page Calendar06 with all month of 2006 and if somebody adds a new item to some date all subscribed users should get a mail.

  * You may use regular expressions in your subscription list. Just add "Calendar06/.*" to your subscription list in your user preferences.

* I've got MonthCalendar_ installed and it looks great. But I wonder if it's quite the right tool for what I'm trying to do. I'm running a wiki for a university course, and I wanted to include a schedule of course events and other stuff.

  * Does each page have its own calendar? *Yes. At least, that is the default - see also next answer.*

  * So if I want to have a centralized calendar, I use the ``[[MonthCalendar(CentralCalendarPage)]]`` notation? *Yes. Or you just jump to that page and view the calendar there.*

* Modified the version above to run with moin--main--1.2 and did a lot of style and logic changes and clarifications. Take a look at it on `OliverGraf/MonthCalendar`_

* It seems that when using the MonthCalendar_(PageOne_*PageTwo_) style, it renders the look properly, with PageOne_ and Two's links in different colours, but the actual links always point to PageOne_.

  * This is on purpose. If you want to change the second calendar, first go to it by clicking on its name in the title area.

* It'd be *incredible* if this output iCalendar_ data. See `Futures:AutomaticCalendaring.`_ -- LionKimbro_

  * the way to do this is to use the VObject_ module to interact with a real ical/vCalendar data structure somehow. but I don'tthink it's trivial to implement. was working this for a while but haven't been ableto think about it for some time now -- MattPrice_

    * What's the problem? See `ActionMarket/IcsProducer`_ for an example. The complicated thing is about recurrences. Simple one-time events are straight-forward to implement. -- MSt_ `[[DateTime(2006-02-28T13:49:33Z)]]`_

* Great module. Is it possible to have a macro that creates a link directly to today for the calendar? Also, is it possible to have the calendar specify a template to use for new pages?

* Is it possible to have Sunday be the start of the week? (For Americans, at least, it's strange to have the week start on Mondays.)

  * Yes. All you need to do in version 2.1 of MonthCalendar_ (built-in to Moin 1.3.5) is change one line in the macro.

    * Could you explain how to do that?

      * Open MoinMoin/macro/MonthCalendar.py and search for SUNDAY. Read the comment.

* I'm using MMDE and have quite a few date entries already, namely in the form localhost:8080/2005-06-09. I'm almost set to use MonthCalendar_ and get a whole bunch more efficient, but I can't be in a date (like 2005-06-09_) and call  ``[[MonthCalendar(,2005,06)]]``  and get links to 2005-06-10_, instead I get links to `2005-06-09/2005-06-10`_. I think I'd like to call MonthCalendar_ with a null BasePage_, or the root document, but I can't figure out how. Does MonthCalendar_ support a way to have a null BasePage_? .. _ChrysRobynQuestion:



  * No. You have to put the calendar on the page you want the date pages below. You can include some dates from another calendar, though.

* What is the purpose of the *r, g, b = cliprgb* etc. code?

  * It is to keep the colour values in some specific range. Used when overlapping dates occur from different calendars getting mixed.

* I've created a Macro to work with OliverGraf_'s [`OliverGraf/MonthCalendar`_]. It lists or includes (by option) all pages for the given month, and sorts them as Upcoming and Past dates. Right now it is being used in `a MoinMoin fork`_, but should be easy to adapt back for use with MoinMoin_. You can see it in action here_. Feel free to leave a message on my user page if you have any interest in it. -- RobertPolyn_

* I am missing the ability to have an automated template like in the NewPage_-macro. I want to have news entries that all use the same template.

* In a standard template as mentioned just above I would perhaps put my addition to Navigation.py that I describe in `GeoffGardiner/NavigationMods`_. This just enable links to the nearest two calendar entries and the calendar parent.

* I have made slight mods to my own copy of MonthCalendar_ as described in `GeoffGardiner/MonthCalendarMods`_. These a) soften the background colour when there is an entry and b) vary the background colour dependent on the contents of the page (only to recognize the headings 'Appointment' and 'To Do').

* How about an option to create a "schedule calendar" that would show info from the subpage on the main calendar page instead of simply as a mouseover? This would make it a **great** for public calendar pages. This style of calendar would probably need to grow to cover the entire width of the page.

* Mixing Anniversary Calendars and normal calendars using ``MonthCalendar(DailyCalendar*YearlyCalendar)]]`` won't work, since currently the daily calendar searches only for ``yyyy-mm-dd`` subpages and so the ``mm-dd`` subpages of the yearly calendar are not shown. I think it should be possible to mix these calendar sort.

* How about making appointments for more than one day. For example a conference week. Since I use the calendar entries also to pin down a small resumee about some appointments, it would be great, if multiple day appointments would be possible. Calendar format could be something like yyyy-mm-d1-yyyy-mm-d2

* How about to add week number in front of every week ? --- Yes please, and have separate references for week notes and month nodes in addition to the day notes.

* Ever considered the possibilty of "moving" a calendar page from one date to another by renaming it?  This would be of some use to me. -- CraigJohnson_ `[[DateTime(2006-01-09T14:26:40Z)]]`_

* It would be fine to be able to call a page template. -- ReimarBauer_ `[[DateTime(2006-01-16T09:27:46Z)]]`_

* I don't like very much the fact, that all calendar subpages are considered as OrphanedPages_ by the system (unless I link to them from outside) -- KrzysztofNosek_ `[[DateTime(2006-02-28T16:10:28Z)]]`_

* What is a convenient way of adding Next Day / Previous Day links into the daily pages?

* I add a ``[[MonthCalendar(ABCEvent*TechnicalSeminar)]]``, but the calendar only shows events in ABCEvent, and show green marks to the calendar about events of Technical Seminar. But when mouse over, no any texts about Technical Seminar. How to solve this problem? -- wanghaic `[[DateTime(2006-03-20T16:10:28Z)]]`_

  * Just click on the name of the other calendar in the calendar's first line to view THAT calendar.

    * I want such a style when a mouse moving on. Is it possible?

       

<strong class="highlight">        .. raw:: html

</strong>        [Table not converted]

      * There is no code in MonthCalendar_ doing this yet. Feel free to submit a patch.

      * I have added a hack to MacroMarket_.  It doesn't do the nice color formatting yet, and if you are interested in doing that feel free to modify my code.

* Is there a way to change the tips in the MonthCalendar_ to reflect that date's contents? I've been trying to change it from displaying the pagename --AnonymousCoward_

  * use ``= important stuff to display =``

  * you can use `my MonthCalendar hack`_ to include date's content and to allow clicking on it

* If feel the need to have MacroCalendar_ supports titles in the form ``'''title'''`` and not only ``= title =`` *(i think it's better for pages where you use the* TableOfContents_ *macro - see* `FeatureRequests/ExcludeHeadingsFromTableOfContent`_*)* so I have created a hack `here <EricVeirasGalisson/MonthCalendarHack>`__

* the 'tooltip' that appears when passing the mouse on a day shows all the titles if they are several ones H1 titles in the page, is it normal?

    -- EricVeirasGalisson_ `[[DateTime(2007-09-14T13:40:50Z)]]`_

* I use moinmoin among other things because of its ability to render reStructredText instead of some sort of wiki text. So it would be nice if MacroCalendar_ is capable of extracting reStructredText titles too.

* I added a macro for calendar sub-pages which allows the display of the calendar day and an offset day.  See `MacroMarket/CalDate`_.

* MonthCalendar_ should not use hardcoded colours. It does not play well with themes. cal-usedday cannot be used to override background colour f.ex PrebenR `[[DateTime(2008-11-08T01:55:05Z)]]`_

  * So your suggestion is what exactly?

* It would be nice if the MonthCalendar_ also can visualize somehow a category given on the page. e.g. if you have something like an approved day for a meeting then you want this be shown in a different color. 

TODO
----

* maybe get a more recent version of `tooltip javascript`_)

-------------------------

 see also AdventCalendar_

.. ############################################################################

.. _HelpOnMacros/MonthCalendar: wiki:MoinMaster:HelpOnMacros/MonthCalendar

.. _iCalendar: http://www.ietf.org/rfc/rfc2445.txt

.. _`Futures:AutomaticCalendaring.`: http://futures.wiki.taoriver.net/moin.cgi/AutomaticCalendaring

.. _VObject: http://wiki.osafoundation.org/bin/view/Jungle/VObject

.. _a MoinMoin fork: http://dev.daviswiki.org/

.. _here: http://www.ant-hill.org/Calendar

.. _MacroMarket: MacroMarket/MultipleMonthCalendarTooltipHack

.. _AnonymousCoward: wiki:Wiki:AnonymousCoward

.. _my MonthCalendar hack: http://wiki.mad.mw/WebFramework/MoinMoin/MonthCalendarMacro

.. _tooltip javascript: http://www.phpclasses.org/browse/file/8698.html

