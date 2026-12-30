# Github Demo

UW Geospatial Data Analysis  
CEE467/CEWA567  
David Shean, Eric Gagliano, Quinn Brencher

## Preparation and discussion
- Make sure you know where to find everything so you can stay on top of your assignments! 
- Log into the [class Jupyterhub](https://jupyter.rttl.uw.edu/2027-winter-cee-467-a) and start your server
    - If you're not able to log on, please let us know ASAP
- Make sure to accept the invitation to join the [UW-GDA organization](https://github.com/UW-GDA) on Github (see [initial setup](../../resources/students/student_initial_setup.md))


## Jupyterhub overview
- Basic interface overview 
    - start a shell
    - start a notebook
    - storage and persistence
    - our jupyterhub will be accessible until June 11, 2027
- Where is this running??

## Shell overview
- Discussion of prompt (jovyan)
- Discussion of file system navigation (all the way to /)
- Commands and arguments
- Tab completion
- `ls -l` - modification timestamps

## Set up git on Jupyterhub
- Get a [personal access token](../../resources/github.md#create-personal-access-token-pat) from Github
- Run the following commands, replacing with your own info
  - `git config --global user.name "Your Name"`
  - `git config --global user.email "you@uw.edu"` (use the email on your Github account)
- Run the following command. Next time you enter your credentials (use the Github token as your password!), they will be saved.
  - `git config --global credential.helper store`

## Basic git / Github workflow
1. Discussion: git vs. github, local vs remote 
2. Use `git clone` to download two repositories to the Jupyterhub:
    - the course book, into your home directory: `cd ~` then `git clone https://github.com/UW-GDA/GDA_Wi27_jupyterbook.git`
    - your Lab 01 repository, into a `labs` folder: `mkdir ~/labs`, `cd ~/labs`, then `git clone [paste url]`. It is in the [UW-GDA organization](https://github.com/UW-GDA) and is named `01_Github_Python-yourusername` (see the [weekly workflow](../../resources/students/student_weekly_workflow.md)). Be careful of where you clone!
3. Try a `git status`
4. Put your name on the assignment on the remote repository
5. Try a `git status`
6. Try `git pull`
7. Now add the date to the assignment on the local repository
8. `git status`
9. Use `git add filename`, `git commit -m "your commit message here"`, and `git push` to push your work up! 
10. Try `git log`

## Lab 01 assignment (due NEXT Friday)
The lab is the notebook `01_lab.ipynb` in the repository you just cloned (`~/labs/01_Github_Python-yourusername`).

Practice before Friday (not graded), in your lab repository:
1. Add a folder `ramblings`
1. Add a file in that folder called `my_thoughts_on_git.txt`
1. Add some of your thoughts
1. Practice the add, commit, push workflow!

We will go over and work on the lab together this Friday. Please come prepared by doing this week's reading. The reading feedback form on the [prep page](01_prep.md) is due before Friday lab.

## Other topics to discuss
* You will make mistakes, it's OK, can always start over with git
* origin, branches, forks, more git log functionality
* du and df
* Best practices with git
    * https://stackoverflow.com/questions/572549/difference-between-git-add-a-and-git-add
    * [Why are a bunch of random files added to my repo?](../../resources/github.md#why-are-a-bunch-of-random-files-added-to-my-repo)

