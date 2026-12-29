# Weekly Procedures for Instructor

## Prepare solutions notebook
* Master notebook with all code, markdown
* Use a '*_solutions.ipynb' filename
* Lives in the private solutions repository (`gda_course_YYYY_solutions_admin`), e.g., `modules/02_NumPy_Pandas_Matplotlib/02_lab_solutions.ipynb`. This is the only copy of the lab that is edited by hand.
* "The solutions repository" on this page always means this private one. The student-readable `gda_course_YYYY_solutions` only receives copies after grading (see "Post solutions" below).
* Add cell tags to mark what students should not see (in JupyterLab, cell tags are in the Property Inspector in the right sidebar):
    * `hide_content`: code is replaced with `# STUDENT CODE HERE`, markdown with `**STUDENT WRITTEN RESPONSE HERE**`
    * `hide_output`: the stored output of a code cell is removed. Leave this tag off to show students the expected output of a hidden cell.
    * `remove_cell`: the cell is left out of the student notebook entirely

## Prepare student notebook
* The student notebook is generated from the solutions notebook with `create_student_version_from_solutions.py`, in the root of the solutions repository. Don't edit the student notebook by hand: fix the solutions notebook and run the script again.
* With the solutions repository and this Jupyter Book repository cloned next to each other, from the solutions repository:
    * `python create_student_version_from_solutions.py 02` updates `02_lab_PREVIEW.ipynb` in the Jupyter Book
    * `python create_student_version_from_solutions.py 02 --template ../02_NumPy_Pandas_Matplotlib` also writes `02_lab.ipynb` and the example images it shows to a clone of the starter code repository (see below)
    * `python create_student_version_from_solutions.py all --check` lists the student notebooks that are out of date, without writing anything
* Commit and push the updated preview in the Jupyter Book
* `./publish_labs.sh 02` (also in the solutions repository) does all of the above in one step: it regenerates the student notebook, then commits and pushes the preview in the Jupyter Book and the notebook in the starter code repository
    * The "Publish labs" Github Action in the solutions repository runs this script on every push to `main` that changes a lab, so in practice pushing the solutions notebook is enough. It needs a repository secret named `PUBLISH_TOKEN`: a fine-grained personal access token with read and write access to the contents of the Jupyter Book and starter code repositories.
    * Work on a branch until a lab is ready: everything pushed to `main` is published

## Prepare a new "starter code" repository in the GDA organization
1. Click green "New" button to create new repo
1. Fill in details:
    * Repository name: 02_NumPy_Pandas_Matplotlib. Use exactly the name of the lab's folder under `modules/` in the solutions repository: that is how the "Publish labs" action finds the starter code repository. (A different name can be listed in a `template_repos.txt` file in the solutions repository, one `NN name` pair per line.)
    * Private 
    * Initialize with README.md
    * Add .gitignore for Python
1. Go to Settings and select checkbox for "Template repository"
1. Clone the repo to local or Jupyterhub (wherever student notebook was prepared)
1. Add the student notebook(s) with the `--template` option described above, then add sample data and any other relevant files
    1. git add, commit, push
1. Optional: update README.md with relevant instructions

## Create the student assignment repositories
See "Assignment distribution" in the [initial setup](instructor_initial_setup.md) for the one-time setup of the `distribute_lab.py` script and the roster.

1. Make sure new students have been invited to the organization and the student team (the script creates a repository for each member of the student team, and lists the students who have not accepted their invitation yet)
1. Check what will be created: `python distribute_lab.py create 02_NumPy_Pandas_Matplotlib --student-team gda_wYYYY_students --admin-team gda_wYYYY_admin --dry-run`
1. Create the repositories: `python distribute_lab.py create 02_NumPy_Pandas_Matplotlib --student-team gda_wYYYY_students --admin-team gda_wYYYY_admin`
    * For each student, this creates a private repository `02_NumPy_Pandas_Matplotlib-username` from the starter code, gives the student write access, adds a `feedback` branch that marks the starting point of the assignment, and opens a "Feedback" pull request
    * The Feedback pull request compares the student's work (default branch) to the starting point (`feedback` branch), and updates every time the student pushes. To open it in a new repository, the script first adds a "Start of assignment" commit that changes no files.
    * `--admin-team` gives the instructor team write access to each repository, so TAs can review and help without being owners of the Github Organization
    * Run the same command again after late adds accept their invitation: students who already have a repository are skipped. To create repositories for a few students only, give a roster file in place of `--student-team`
    * Private, so students can't see each other's answers before the deadline. Only the student, the instructor team and the owners of the Github Organization can see a repository.
    * Students who have not yet accepted the invitation to join the organization are not in the student team yet, so they get no repository. The script lists them each time it runs.

## Create Canvas assignment
#### First Week
* Type: Assignment
* Name: 02_NumPy_Pandas_Matplotlib
* Due: midnight on the following Friday
* Points: 20
* More Options:
> Find your assignment repository (`02_NumPy_Pandas_Matplotlib-username`) in the UW-GDA organization: https://github.com/UW-GDA. When completed, submit the url to your repo here on canvas.
    * Submission Type: Online, Website URL
* Save and Publish

#### Subsequent Weeks
* Duplicate previous assignment
    * Update Name
    * Update assignment repository name
    * Update Due Date

## Post to Slack
* Create new channel: 02_NumPy_Pandas_Matplotlib
* Let students know their assignment repositories are ready in the Github Organization
* Post link to Canvas assignment for submission

#### Optional: Updating assignment repo
* If you discover errors or need to update the assignment materials after distribution...
* Can be messy with Jupyter notebooks, after students start modifying the assignment notebook, especially if they are new to git
* If updates are absolutely needed, students can do the following:
    * `git remote add upstream https://github.com/UW-GDA/02_NumPy_Pandas_Matplotlib`
    * `git pull upstream master`

## Teach it!
During class:  
* Open slack channel
* Go to the Github Organization and open your assignment repository
* Open terminal on Jupyterhub, cd to `~/labs` subdirectory
* `git clone [assignment_url]`
* From file browser, open the relevant notebook(s)
* Work through interactive examples
* Optional: preserve interactive demo
    * Clean up and `git commit` the notebooks
    * `git push` to preserve in the starter code repo

# Grading
### Canvas
* Open Canvas SpeedGrader
* Sort by time of submission
* Click on url pointing to student's Github repo (opens new browser tab)
* Optional: quickly view rendered notebook in Github to make sure figures are properly included (`%matplotlib inline` before submission)
    * If not, send message on Slack

### Github
* Every student repository already has a "Feedback" pull request, opened when the repository was created
* If one is missing (e.g., the create command was interrupted), this opens it in every repository that does not have one:
    * `python distribute_lab.py feedback 02_NumPy_Pandas_Matplotlib --student-team gda_wYYYY_students`
    * Add `--admin-team gda_wYYYY_admin` to also give the instructor team access to repositories that were created without it
* To do the same by hand for a single repository:
    * If feedback branch does not exist:
        * Click on "commits" header
        * Find the last instructor commit (before students modified), click on the `<>` icon next to the github hash (e.g., "f2aca22") to browse files at that commit
        * Create a new "feedback" branch
            * Click on button that says "Tree: f2aca22c94"
            * In dropdown, type "feedback" and hit enter
    * Create a new Pull Request:
        * Click "New pull request" button
        * Under "base:" select the new "feedback" branch
        * Under "compare:" select master branch
        * Should create new dialog
        * Enter "Feedback" in the title (may need to replace existing commit message)
        * Click green "Create pull request" button
* Once the Pull Request has been created
    * Wait a few seconds, and the review-notebook-app bot should add a new cell in the Conversation with a purple button for ReviewNB
        * Click that to open in ReviewNB, see instructions below
    * Can add general comments in the PR discussion

### ReviewNB (https://www.reviewnb.com/)
* With the Pull Request open in ReviewNB, click the Changes tab
* This will render the original notebook on the left, and the student's updated notebook on the right, with new code or output highlighted in green
* To comment on a particular cell/output, hover the mouse, then click the `+` icon to the left of the cell
    * Can enter text as you would on Github, with markdown and other formatting
    * Click the green button to save the comment
* Comments are also posted to the Feedback pull request on Github, where the student reads them

### Canvas
* Add final grade in SpeedGrader
* Respond to any Canvas comments

## Post solutions notebook to Github solutions repo
After a lab is graded, copy its folder from the private solutions repository to the student-readable one. With both repositories cloned next to each other:

```
cd gda_course_YYYY_solutions
git pull
rsync -a --exclude .ipynb_checkpoints ../gda_course_YYYY_solutions_admin/modules/02_NumPy_Pandas_Matplotlib modules/
git add modules/02_NumPy_Pandas_Matplotlib
git commit -m "Add lab 02 solutions"
git push
```

* Students see it right away (the student team has "Read" access)
* Never push the private solutions repository itself to the student-readable one: that would release every lab at once

## Send Slack message
* Let student's know grading is done, and provide link to solutions notebook
* Remind students about weekly procedures and ask them to merge the feedback PR when finished

# Troubleshooting
* The "Publish labs" action failed with a timeout or a network error
    * Run it again (Actions tab of the solutions repository, "Publish labs", "Run workflow", with the lab numbers). Labs that are already up to date are left alone.
* The "Publish labs" action failed with an authentication or permission error
    * `PUBLISH_TOKEN` has expired, or does not include the repository. Create a new fine-grained personal access token (resource owner: the Github Organization; "Contents: Read and write" on the Jupyter Book and the starter code repositories) and replace the secret in the solutions repository's Settings.
* The "Publish labs" action skipped a starter code repository
    * Its name does not match the lab's folder name under `modules/` (see "Prepare a new starter code repository")
* `distribute_lab.py` stopped part way through
    * Run the same command again. Steps that are already done are skipped.
* `distribute_lab.py` reports a permission error
    * Log in as an owner of the Github Organization, with the `admin:org` scope (see [initial setup](instructor_initial_setup.md))
* A student cannot find their assignment repository
    * They have not accepted the invitation to the organization (the script lists these students), or they joined after the repositories were created. Once they have accepted, run the `create` command again.
* ReviewNB does not show a student repository
    * Give the app access to all repositories (see [initial setup](instructor_initial_setup.md))
* A notebook that used to work fails on the Jupyterhub
    * Run `hub_test.py` for that notebook on the hub (see [initial setup](instructor_initial_setup.md)) to see the failing cell and the peak memory
