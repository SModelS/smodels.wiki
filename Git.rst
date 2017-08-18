#format rst

`[[LockedPage()]]`_

.. contents::

Git
===

Access
------

SModelS uses Gitolite, which adds access control to Git. Only authorized machines can download and/or edit the code. We have set different permissions for the users/developers, so the code can be protected from unwanted changes.

Machine Authorization
~~~~~~~~~~~~~~~~~~~~~

To authorize your machine(s) and gain access to the repository, please proceed with the following steps:

1. Check if you already have an ssh key on your current user account:

   ::

        $ ls ~/.ssh/

   If there are the two files "id_rsa" and "id_rsa.pub", continue with (3). Else continue with (2).

#. Create a new ssh key:

   ::

        $ ssh-keygen

   This program will prompt you for several options. Just hit enter to stay with the default values. You should now have the two files in the directory mentioned in 2).

#. Send me your public key ("id_rsa.pub") via email (`wolfgang.waltenberger@gmail.com`_). I will add it to a list of authorized keys.

Repeat the above steps for each machine you want to authorize. When sending me the key, describe the origin of the key (e.g., notebook, work, home), since I need to be able to identify individual keys in case you want me to remove or update a key later. Also, we recommend to do it for the smodels machine.

As soon as I have authorized your key, I will send you a confirmation email.

Downloading the repository
~~~~~~~~~~~~~~~~~~~~~~~~~~

After your machine has been authorized you can download the repository using:

::

   $ git clone git@smodels.hephy.at:smodels <local folder name>

and you should receive the master branch. To check which branches are available in the repository:

::

   $ git branch -a

and to download a specific branch:

::

   $ git checkout -b <branch name> origin/<branch name>

Note that we switched the repository name from SMSDecomposition to smodels. I have also updated the guidelines in the wiki according to the workflow using Gitolite. If you are actively developing please read the branching model carefully. If you have doubts, please refer to Vincent Driessen's branching model, which serves as an ideal for our branching model.

Permissions
~~~~~~~~~~~

Please note that SModelS users are only allowed to read the master branch. It is checked out automatically upon cloning the repository. SModelS developers have reading access for every branch but writing access only for develop and their own, newly created branches. As soon as you are authorized, you can check your permissions using the following command:

::

   $ ssh git@smodels.hephy.at

I you have any further questions regarding ssh keys or Git in general, please feel free to contact me.

Command Summary
---------------

This is a summary of git commands to provide you with everything you need for a common workflow. The branching workflow itself follows a workflow proposal by Vincent Driessen (http://nvie.com/posts/a-successful-git-branching-model/).

There are countless free tutorials available. One notable interactive example: http://pcottle.github.io/learnGitBranching/

Get the repository
~~~~~~~~~~~~~~~~~~

::

   git clone git@smodels.hephy.at:smodels <optional: folder name>

Get a remote branch
~~~~~~~~~~~~~~~~~~~

The ``clone`` command only fetches you the ``master`` branch. To get another branch from the remote repository, you need to ``checkout`` desired branch, e.g. ``develop``:

::

   git checkout -b develop origin/develop

``origin`` stands for the remote repository.

The ``checkout`` command switches your current branch. The ``-b`` flag creates a local branch, if it does not already exist. The first parameter (``develop``) is the name of the local branch. You can set whatever name you like, but it's easier to remember if it's the same or a similar name to the remote branch. The second parameter ('origin/develop') is the name of the remote branch, that your local branch derives from. Git should tell you:

::

   Branch refactoring set up to track remote branch refactoring from origin.
   Switched to a new branch 'refactoring'

Create a new local branch
~~~~~~~~~~~~~~~~~~~~~~~~~

First, create a new local branch:

::

   git checkout -b my_branch

Branches always derive from another one (with the exception of the ``master`` branch). If you use the command like above, you will create a new branch out of the branch that is currently active. To create a new branch out of a specific existing branch:

::

   git checkout -b my_branch develop

The latter is always safer.

Add files
~~~~~~~~~

When you create files in the repository, you need to ``add`` them in git to be tracked from now on:

::

   git add foobar.py

Remove files
~~~~~~~~~~~~

To remove a file permanently:

::

   git rm foobar.py

To remove a file from the repository but keep it on the disk:

::

   git rm --cached foobar.py

Add changes
~~~~~~~~~~~

Whenever you make modify files in the repository you need to ``add`` these changes to be staged for ``commit``.

::

   git add foobar.py

Because this can be quite annoying, you can use the ``-a`` flag when committing (more in the ``commit`` section)

Commit
~~~~~~

To commit changes simply use ``commit``:

::

   git commit -m "My first commit"

Please always add a commit message (``-m`` followed by a message in quotation marks). If you want to automatically add modified files to the commit, add the ``-a`` flag (as mentioned above):

::

   git commit -am "My second commit"

Push changes to the remote repository
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Commits are only performed locally. To ``push`` your local changes to the remote repository use ``push``:

::

   git push origin

This pushes your current local branch to the remote repository (``origin``). If there is a branch with the same name on ``origin``, this remote branch will be overridden. If there is no such branch, a new one will be created. If you are working in a branch that you got from the remote repository, or your branch has been pushed once before, you can leave out ``origin``. This is because your local branches remember, if there is reference to a remote branch:

::

   git push

To push a specific branch:

::

   git push origin <branch>

If you want to specify what gets pushed where exactly:

::

   git push origin <local-branch-name>:<remote-branch-name>

Pull changes from the remote repository
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Before you start working on a branch, you should always ``pull`` the latest version from the repository. This is similar to SVN's update.

::

   git pull

Without arguments this performes 'git fetch' and 'get merge' for every local branch, that has a reference to a remote branch. To ``pull`` a specific branch into the current branch (includes ``merge``!):

::

   git pull origin <branch>

List local branches
~~~~~~~~~~~~~~~~~~~

::

   git branch

This lists all your local branches. The one marked with an asterisk (``*``) is the current branch.

Change current branch
~~~~~~~~~~~~~~~~~~~~~

::

   git checkout <branch>

Revert local changes
~~~~~~~~~~~~~~~~~~~~

::

   git fetch origin
   git reset --hard origin/master

This reverts your local changes to the state of the remote repository.

Merge branches
~~~~~~~~~~~~~~

::

   git merge <branch>

This merges the branch ``<branch>`` into the current branch.

Delete branch
~~~~~~~~~~~~~

::

   git branch -d <branch>

Branching workflow
------------------

There are two main branches. These are ``master`` and ``develop``. ``master`` should always be kept in a stable state. ``develop`` is used for ongoing development purposes. Only when the software state in ``develop`` is considered stable it can be merged into ``master``.

Besides these two main branches there is currently ``refactoring``. It is mainly used by Andre and Wolfgang M.

Merging ``develop`` into ``master`` should not be performed without consulting the team and letting others test the software thoroughly.

Basic workflow
~~~~~~~~~~~~~~

Before starting your work you should always get the recent version of the branches with

::

   git pull

While working, commit early and often:

::

   git commit -am "My message"

When you have finished, push your changes to the remote repository:

::

   git push

Feature branches and personal branches
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

You can also create feature branches or your own personal branches. Feature branches are dedicated to a specific feature that is to be worked on. Personal branches can be useful if you want to present your changes to someone else before pushing them to ``develop``. Both feature branches and personal branches follow the same workflow. In the following example I'm creating a local branch ``wolfgang`` out of ``develop`` and then I'll push it to the remote repository (assuming I've committed changes to my branch):

::

   git checkout -b wolfgang develop
   ... (performing changes and committing them)
   git push origin wolfgang

Now someone else can checkout my branch and review the code:

::

   git checkout -b wolfgang origin/wolfgang

Hotfix
~~~~~~

If a hotfix needs to be applied (e.g. errors in simple calculations), a new branch called ``hotfix`` should be created. It has to be branched out of the ``master`` branch:

::

   git checkout -b hotfix master

After applying the changes in the ``hotfix`` branch it can be merged into all the other branches:

::

   git checkout master
   git merge hotfix
   ...
   git checkout develop
   git merge hotfix

Pretty branch graphs
--------------------

Add the following lines to your ``~/.gitconfig`` file:

::

   [alias]
   lg1 = log --graph --abbrev-commit --decorate --date=relative --format=format:'%C(bold blue)%h%C(reset) - %C(bold green)(%ar)%C(reset) %C(white)%s%C(reset) %C(dim white)- %an%C(reset)%C(bold yellow)%d%C(reset)' --all
   lg2 = log --graph --abbrev-commit --decorate --format=format:'%C(bold blue)%h%C(reset) - %C(bold cyan)%aD%C(reset) %C(bold green)(%ar)%C(reset)%C(bold yellow)%d%C(reset)%n''          %C(white)%s%C(reset) %C(dim white)- %an%C(reset)' --all
   lg = !"git lg1"

The you can use the aliases ``lg`` and ``lg2`` to display pretty branch graphs:

::

   git lg

See http://stackoverflow.com/a/9074343/1809175

.. ############################################################################

.. _wolfgang.waltenberger@gmail.com: mailto:wolfgang.waltenberger@gmail.com

