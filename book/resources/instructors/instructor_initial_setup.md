# Initial Setup for Instructor

We use multiple platforms during this course, which required some prep before the quarter started.

## Repositories
Everything lives in the [UW-GDA](https://github.com/UW-GDA) Github Organization. Lab notebooks are edited in one place only, the private solutions repository. The student versions are generated from it.

| Repository | Who can see it | What it holds |
| --- | --- | --- |
| `gda_course_YYYY_solutions_admin` | admin team | The completed lab notebooks (`modules/NN_Name/NN_lab_solutions.ipynb`), the scripts that generate and publish the student versions, and `hub_test.py`. The only place labs are edited. |
| `GDA_WiYY_jupyterbook` | public | This Jupyter Book: pages, demo notebooks, and a read-only preview of each lab (`NN_lab_PREVIEW.ipynb`) |
| Starter code repositories, one per lab (e.g., `02_NumPy_Pandas_Matplotlib`) | admin team | The student version of the lab and its data. Template for the student repositories. Reused from year to year. |
| `NN_Name-username` | one student and the admin team | The student's private copy of a starter code repository |
| `gda_course_YYYY_solutions` | admin team and student team | Solutions, released one lab at a time after grading |
| [`uwgda-image-living`](https://github.com/UW-GDA/uwgda-image-living) | public | The Jupyterhub image (see its README for how to change and release it) |

## Start of a new quarter
A checklist of what has to be redone each year. Details are in the sections below and in the [weekly workflow](instructor_weekly_workflow.md).

1. Create this year's Jupyter Book repository from last year's, update the dates, and create a Read the Docs project for it
1. Create this year's two solutions repositories: `gda_course_YYYY_solutions_admin` from last year's, and an empty `gda_course_YYYY_solutions`
1. Create this year's admin and student teams, and give them access to the solutions repositories (see "Create teams")
1. In the admin solutions repository, point the "Publish labs" Github Action to this year's Jupyter Book (`BOOK_REPO` in `.github/workflows/publish.yml`), and add a new `PUBLISH_TOKEN` secret that does not expire before the end of the quarter (see the [weekly workflow](instructor_weekly_workflow.md))
1. Run the "Publish labs" action once for `all` labs, so the Jupyter Book and the starter code repositories match the solutions
1. Release this year's Jupyterhub image (a new year tag, see the image repository's README), request the Jupyterhub, and test it (see "Jupyterhub")
1. Check that ReviewNB can see all repositories (see "ReviewNB")
1. Create the Slack workspace, send the background questionnaire, and invite the students (see "Assignment distribution")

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
1. Admin team: "gda_wYYYY_admin" (instructors and TAs)
1. Student team: "gda_wYYYY_students"

#### Solutions repos
There are two. Students must never get access to the first one.
1. "gda_course_YYYY_solutions_admin": Private. The complete solutions, edited all quarter (see the [weekly workflow](instructor_weekly_workflow.md)).
    * Go to "Settings" tab (upper right) and "Collaborators and teams"
    * Add the admin team with role "Admin". Do not add the student team.
1. "gda_course_YYYY_solutions": Private. Starts empty (a README only). After each lab is graded, its solutions are copied here for student review.
    * Add the admin team with role "Admin"
    * Add the student team with role "Read"

## Assignment distribution
*Note: Through 2026 we used Github Classroom for this. Github retired Github Classroom on August 28, 2026.*

Each week, every student gets a private copy of a "starter code" repository in the Github Organization, named with their username appended (e.g., `02_Python_Core_Packages-username`). The script [`distribute_lab.py`](https://github.com/UW-GDA/GDA_Wi27_jupyterbook/blob/main/book/resources/instructors/distribute_lab.py) creates these repositories, along with the "Feedback" pull requests used for grading. See the [weekly workflow](instructor_weekly_workflow.md) for how it is used each week.

1. Install the [Github CLI](https://cli.github.com) on your own computer and log in with `gh auth login`, using an account that is an owner of the Github Organization
    * The login needs permission to manage the organization: check with `gh auth status` that the token scopes include `admin:org`, and add it with `gh auth refresh -s admin:org` if not
    * TAs who will run the script need to be added as owners of the Github Organization. TAs who only grade just need to be in the admin team.
1. Download `distribute_lab.py` (it only needs Python and the Github CLI)
1. Export the responses to the background questionnaire as a csv file (`roster.csv`). The script finds the column of github usernames by looking for "github" in the column names (or use `--column`).
    * This file contains student information. Keep it on your computer, and never add it to a public repository.
1. Invite the students to the organization and the student team:
    * `python distribute_lab.py invite roster.csv --student-team gda_wYYYY_students`
    * Each student receives an email invitation from Github, which they must accept
1. As students add the course or fix a mistyped username, update `roster.csv` and run the same command again. Students who were already invited are skipped.
1. The roster is only needed for inviting. Each week, the script creates the assignment repositories for the members of the student team.

Add `--dry-run` to any command to see what it would do without changing anything.

## Jupyterhub
We use the UW-IT [JupyterHub for Teaching](https://itconnect.uw.edu/learn/tools/jupyterhub-for-teaching/) service. See also the general [Jupyter Notes](../jupyter.md).

1. Register the course with UW-IT before the quarter starts. In the request:
    * Give our custom image, `ghcr.io/uw-gda/uwgda-image-living`, with the year tag (e.g., `2027`). The year tag always points to the newest release for that year, and the hub pulls it each time a server starts, so a new release reaches students the next time they start their server.
    * Ask for the memory and storage the labs need. For W2027 we requested and received 8 GB of memory and 20 GB of storage per student.
1. Students get access through the Canvas course roster. Anyone else (e.g., a TA who is not in Canvas) can be added in the hub's admin panel (`<hub url>/hub/admin`).
1. Add the hub url to the [student initial setup](../students/student_initial_setup.md) and pin it on Slack
1. Test every notebook on the hub before the quarter starts, and again after the image changes. In a terminal on the hub, clone the Jupyter Book and the admin solutions repository next to each other, then run `python hub_test.py` in the solutions repository. It runs every demo and solutions notebook and reports which ones fail, with run time and peak memory. Instructions are at the top of the script.
1. UW-IT removes the hub some time after the quarter ends (June 11, 2027 for W2027). Remind students to download what they want to keep (see [migrating from the Jupyterhub](../jupyterhub_migration.md)).

## ReviewNB
* https://github.com/marketplace/review-notebook-app
* Install in Github Organization
* Under "Repository access" for the app (Organization Settings, GitHub Apps, ReviewNB, Configure), choose "All repositories". With "Only select repositories", ReviewNB cannot see the student repositories that are created each week.
