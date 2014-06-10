#acl Known:read,write,revert All:read
<<LockedPage()>>

= Git =

I've started with a summary of git commands to provide you with everything you need for a common workflow. The branching workflow itself follows a workflow proposal by Vincent Driessen ([[http://nvie.com/posts/a-successful-git-branching-model/]]). I will summarize this as well on Mon 30 September 2013.

If you need an in-depth tutorial, I can provide you with resources. I will also gladly answer all your questions regarding git via e-mail or Skype.

<<TableOfContents()>>

== Command Summary ==

=== Get the repository ===
{{{
git clone git@smodels.hephy.at:smodels <optional: folder name>
}}}

=== Get a remote branch ===

The `clone` command only fetches you the `master` branch. To get another branch from the remote repository, you need to `fetch` all the remote branches first:
{{{
git fetch origin
}}}
`origin` stands for the remote repository. You can now checkout the desired branch, e.g. `develop`:
{{{
git checkout -b develop origin/develop
}}}
The `checkout` command switches your current branch. The `-b` flag creates a local branch, if it does not already exist. The first parameter (`develop`) is the name of the local branch. You can set whatever name you like, but it's easier to remember if it's the same or a similar name to the remote branch. The second parameter ('origin/develop') is the name of the remote branch, that your local branch derives from. Git should tell you:
{{{
Branch refactoring set up to track remote branch refactoring from origin.
Switched to a new branch 'refactoring'
}}}

=== Create a new local branch ===

First, create a new local branch:
{{{
git checkout -b my_branch
}}}
Branches always derive from another one (with the exception of the `master` branch). If you use the command like above, you will create a new branch out of the branch that is currently active. To create a new branch out of a specific existing branch:
{{{
git checkout -b my_branch develop
}}}
The latter is always safer.

=== Add files ===

When you create files in the repository, you need to `add` them in git to be tracked from now on:
{{{
git add foobar.py
}}}

=== Remove files ===

To remove a file permanently:
{{{
git rm foobar.py
}}}
To remove a file from the repository but keep it on the disk:
{{{
git rm --cached foobar.py
}}}

=== Add changes ===

Whenever you make modify files in the repository you need to `add` these changes to be staged for `commit`.
{{{
git add foobar.py
}}}
Because this can be quite annoying, you can use the `-a` flag when committing (more in the `commit` section)

=== Commit ===

To commit changes simply use `commit`:
{{{
git commit -m "My first commit"
}}}
Please always add a commit message (`-m` followed by a message in quotation marks). If you want to automatically add modified files to the commit, add the `-a` flag (as mentioned above):
{{{
git commit -am "My second commit"
}}}

=== Push changes to the remote repository ===

Commits are only performed locally. To `push` your local changes to the remote repository use `push`:
{{{
git push origin
}}}
This pushes your current local branch to the remote repository (`origin`). If there is a branch with the same name on `origin`, this remote branch will be overridden. If there is no such branch, a new one will be created. If you are working in a branch that you got from the remote repository, or your branch has been pushed once before, you can leave out `origin`. This is because your local branches remember, if there is reference to a remote branch:
{{{
git push
}}}
To push a specific branch:
{{{
git push origin <branch>
}}}
If you want to specify what gets pushed where exactly:
{{{
git push origin <local-branch-name>:<remote-branch-name>
}}}

=== Pull changes from the remote repository ===

Before you start working on a branch, you should always `pull` the latest version from the repository. This is similar to SVN's update.
{{{
git pull
}}}
Without arguments this performes 'git fetch' and 'get merge' for every local branch, that has a reference to a remote branch. To `pull` a specific branch into the current branch (includes `merge`!):
{{{
git pull origin <branch>
}}}

=== List local branches ===

{{{
git branch
}}}
This lists all your local branches. The one marked with an asterisk (`*`) is the current branch.

=== Change current branch ===

{{{
git checkout <branch>
}}}

=== Revert local changes ===

{{{
git fetch origin
git reset --hard origin/master
}}}
This reverts your local changes to the state of the remote repository.

=== Merge branches ===

{{{
git merge <branch>
}}}
This merges the branch `<branch>` into the current branch.

=== Delete branch ===

{{{
git branch -d <branch>
}}}


== Branching workflow ==

There are two main branches. These are `master` and `develop`. `master` should always be kept in a stable state. `develop` is used for ongoing development purposes. Only when the software state in `develop` is considered stable it can be merged into `master`.

Besides these two main branches there is currently `refactoring`. It is mainly used by Andre and Wolfgang M.

Merging `develop` into `master` should not be performed without consulting the team and letting others test the software thoroughly.

=== Basic workflow ===

Before starting your work you should always get the recent version of the branches with
{{{
git pull
}}}
While working, commit early and often:
{{{
git commit -am "My message"
}}}
When you have finished, push your changes to the remote repository:
{{{
git push
}}}

=== Feature branches and personal branches ===

You can also create feature branches or your own personal branches. Feature branches are dedicated to a specific feature that is to be worked on. Personal branches can be useful if you want to present your changes to someone else before pushing them to `develop`. Both feature branches and personal branches follow the same workflow. In the following example I'm creating a local branch `wolfgang` out of `develop` and then I'll push it to the remote repository (assuming I've committed changes to my branch):
{{{
git checkout -b wolfgang develop
... (performing changes and committing them)
git push origin wolfgang
}}}
Now someone else can checkout my branch and review the code:
{{{
git checkout -b wolfgang origin/wolfgang
}}}

=== Hotfix ===

If a hotfix needs to be applied (e.g. errors in simple calculations), a new branch called `hotfix` should be created. It has to be branched out of the `master` branch:
{{{
git checkout -b hotfix master
}}}
After applying the changes in the `hotfix` branch it can be merged into all the other branches:
{{{
git checkout master
git merge hotfix
...
git checkout develop
git merge hotfix
}}}

== Pretty branch graphs ==

Add the following lines to your `~/.gitconfig` file:
{{{
[alias]
lg1 = log --graph --abbrev-commit --decorate --date=relative --format=format:'%C(bold blue)%h%C(reset) - %C(bold green)(%ar)%C(reset) %C(white)%s%C(reset) %C(dim white)- %an%C(reset)%C(bold yellow)%d%C(reset)' --all
lg2 = log --graph --abbrev-commit --decorate --format=format:'%C(bold blue)%h%C(reset) - %C(bold cyan)%aD%C(reset) %C(bold green)(%ar)%C(reset)%C(bold yellow)%d%C(reset)%n''          %C(white)%s%C(reset) %C(dim white)- %an%C(reset)' --all
lg = !"git lg1"
}}}
The you can use the aliases `lg` and `lg2` to display pretty branch graphs:
{{{
git lg
}}}
See http://stackoverflow.com/a/9074343/1809175
