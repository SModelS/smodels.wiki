= Software testing =

||<#000000>||
||<#00FF00> ''Some parts need further discussion. They are marked with a green box like this one.''||
||<#000000>||

||<#000000>||
||<#00FF00> How is the code tested at this point? Who will be notified about bugs when they're discovered? (WM). Currently there are these simple hand-made tests in ./regression, but nobody is notified, and they are not used by anyone but me (WW). Also, a migration from these hand-made tests to a standard solution should be envisaged. So on summary: there is much room for improvement here, suggestions are welcome (WW). ||
||<#000000>||



== Unit testing ==

||<#000000>||
||<#00FF00> If necessary, we could apply ''test driven development'' (TDD). Although the development time seems to rise in this process, it allows others to make changes in the code while maintaining overall integrity. (WM)  Yes, I very much want to go in that direction. Currently we have these simple regression test scripts (see above), but there's much room for improvement (WW). ||
||<#000000>||
