# Initial Setup for Instructor

We use multiple platforms during this course, which required some prep before the quarter started.

## Slack
### Create a new Slack workspace
1. Go to https://slack.com/create
1. Recommend naming with course name and year:
    * Geospatial Data Analysis: W2020
    * In settings, scroll down to "Workspace Name & URL" and update to uwgda2020.slack.com
1. Optional: add a unique icon (useful if you are logged into many workspaces on Desktop app)
1. For a 10-week course with ~15 students, the free plan was sufficient. For larger classes, you might hit the 10K message limit during the quarter, in which case, some early messages will not longer be visible.

### Set up workspace
1. Add private `#admin` channel for TAs, IT staff
1. Add public `#it_help` channel for students to get help with Jupyter issues
1. Add public `#project` channel for discussion of student projects (will see more activity later in quarter)
1. Limit permissions on the `#general` channel so only admins and specific users can post
1. On the `#general` channel, post a new welcome message and create a quick-reference list of links to the various resources that will be used throughout the course (Jupyterhub url, Github Organization url, etc.).  
   * Pin this by clicking the three dots in upper right corner o fthe message and selecting "Pin to channel".  
   * Add a note that students can always find this list by clicking the Pin icon near top of the channel.
1. Review and modify additional workspace settings and configuration on the Slack website
1. Can use "Manage members" to set TAs or other course admin to "Workspace Admin" if desired.

### Invite students
1. Can do this with list of email addresses or click the "Get an invite link to share" and send to email list
1. Set default channels to join (add the new channels you created above)

## Github
If you don't already have a Github account, create one: https://help.github.com/en/github/getting-started-with-github/signing-up-for-a-new-github-account

## Github Organization
### Create a new Organization
1. Click the + icon in upper right hand corner of Github landing page after logging in.
1. Choose the "Free" option (can sign up for edu account later)
1. Use a simple name for the Organization (e.g., "UW-GDA")
1. Select "My personal account" so you can maintain control over the Organization

#### Invite members
1. Students will create accounts and enter their github usernames in the background questionnaire
1. Invite them to the organization and the student team with the `invite` command described under "Assignment distribution" below (or one at a time from the "People" tab)

### Settings
1. Base permissions -> None
1. Repostory creation -> enable Private

### Create teams
These will have different priveleges, and can be selectively assigned to repos in the Organization
1. Admin team: "wYYYY_admin"
1. Instructor team: "wYYYY_instructors"
1. Student team: "wYYYY_students"

#### Solutions repo
1. Create a Private repo called "gda_course_YYYY_solutions", where you will post solutions each week for student review
1. Go to "Settings" tab (upper right) and "Manage access"
1. Add teams:
  * instructor team with role "Write"
  * admin team with role "Maintain"
  * student team with role "Read"

## Assignment distribution
*Note: Through 2026 we used Github Classroom for this. Github retired Github Classroom on August 28, 2026.*

Each week, every student gets a private copy of a "starter code" repository in the Github Organization, named with their username appended (e.g., `02_Python_Core_Packages-username`). The script [`distribute_lab.py`](https://github.com/UW-GDA/GDA_Wi27_jupyterbook/blob/main/book/resources/instructors/distribute_lab.py) creates these repositories, and later opens the "Feedback" pull requests used for grading. See the [weekly workflow](instructor_weekly_workflow.md) for how it is used each week.

1. Install the [Github CLI](https://cli.github.com) on your own computer and log in with `gh auth login`, using an account that is an owner of the Github Organization
    * TAs who will run the script need to be added as owners of the Github Organization
1. Download `distribute_lab.py` (it only needs Python and the Github CLI)
1. Export the responses to the background questionnaire as a csv file (`roster.csv`). The script finds the column of github usernames by looking for "github" in the column names (or use `--column`).
    * This file contains student information. Keep it on your computer, and never add it to a public repository.
1. Invite the students to the organization and the student team:
    * `python distribute_lab.py invite roster.csv --team wYYYY_students`
    * Each student receives an email invitation from Github, which they must accept
1. As students add the course or fix a mistyped username, update `roster.csv` and run the same command again. Students who were already invited are skipped.

Add `--dry-run` to any command to see what it would do without changing anything.

## Jupyterhub
See Initial Setup section in general [Jupyter Notes](../jupyter.md)

## ReviewNB
* https://github.com/marketplace/review-notebook-app
* Install in Github Organization
