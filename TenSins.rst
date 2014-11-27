#acl +DeveloperGroup:read,write,revert -All:write,read Default
<<LockedPage()>>

* Do not create a public page without letting everyone know, the top of your new page MUST look like the top of this page with a locked sign on it. Every page should contain: 

{{{#acl +DeveloperGroup:read,write,revert -All:write,read Default
<<LockedPage()>>}}}

* In info.txt, only publication can superseed a publication, a conf note or PAS can not superseed a publication. 
