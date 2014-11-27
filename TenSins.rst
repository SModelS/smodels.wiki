#acl +DeveloperGroup:read,write,revert -All:write,read Default
<<LockedPage()>>

* Do not create a public page without letting everyone know. Every page should contain: 

{{{#acl +DeveloperGroup:read,write,revert -All:write,read Default
<<LockedPage()>>}}}

* In info.txt, only publication can superseed a publication, a conf note or PAS can not superseed a publication. 
