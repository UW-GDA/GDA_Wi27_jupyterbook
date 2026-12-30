# Student weekly workflow

## Getting Assignments
1. Join the new Slack channel for the lab
1. Go to the [UW-GDA organization](https://github.com/UW-GDA) on Github (make sure you are logged in) and find your assignment repository
    * A private repository is created for you each week. It has the name of the lab with your github username appended (for example, `02_NumPy_Pandas_Matplotlib-username`)
    * If you don't see your repository, check that you accepted the invitation to join the UW-GDA organization (see [initial setup](student_initial_setup.md)), then post on Slack
1. Click on your assignment repository
1. Click the big green Code button and copy the default https URL (something like `https://github.com/UW-GDA/02_NumPy_Pandas_Matplotlib-username.git`)
1. On the course Jupyterhub, open a new terminal
1. If you haven't already, I recommend you create a directory called labs (`mkdir labs`) and `cd labs`
1. Clone your assignment repo: `git clone [paste url]`

## Do the Assignment
1. Read the instructions and introduction/background
   * I recommend you skim through entire notebook to gauge effort required, and plan accordingly (don’t wait until an hour before the deadline on Friday to start)
1. Write code to answer questions
1. Discuss questions and issues with others during lab and on Slack
1. Remember to `git add` and `git commit` your modified files as you make progress to record "checkpoints" in your work

## Getting help
When you're confused or stuck, don't despair! Try the following:
   1. See if you can find a solution on the internet (e.g., StackOverflow)
       * If dealing with an unfamiliar error message, try copying the message and pasting in Google search
       * Make sure to remove any filenames, variable names, or other values specific to your case, just include core error message
   2. If the issue comes up during lab, consult with your neighbor or others in your group.
   3. If everyone is stumped, raise your hand (or ping on Zoom/Slack) and instructor or TA will help.
   4. Outside of lab, post questions on the Slack channel for the week (e.g., #03)
       * Please include a description of what you tried, what you observed, and either include a screenshot showing the error/output, and/or copy output and paste as a code block on Slack (can create with '>' character)
       * If you haven't received a response from someone within 24 hours, send a Slack message in the same thread with a Mention (@ symbol followed by username) for the instructor and TA

Note: I really appreciate it when people follow up because they genuinely want to understand something, rather than just producing some output and quickly moving on to the next question (though I understand there’s only so much time, and lots of content).

## Submitting Completed Assignments
Follow the "Submit your work" steps at the end of each lab notebook. In short: restart the kernel and run all cells, commit and push the notebook, check that it displays on Github, then submit the URL of your repository to the lab's assignment on Canvas.

## Reading your feedback
1. An instructor or the TA reviews your work and leaves comments on the pull request named "Feedback" in your repository. Comments on notebook cells are made with ReviewNB.
1. To read them: open your repository on Github, click the Pull requests tab, open the Feedback pull request, then click the purple ReviewNB button.
1. Reply to comments, follow up on anything unclear, and tell us if we made a mistake in grading.
1. Your grade is posted on Canvas.
1. Solutions are posted to the solutions repository in the UW-GDA organization. They are one way to solve the problems, not the only way and not always the best.

## Important notes
* **Check your results.** It is easy to make a plot or compute a number. To help strengthen your intuition, stop and ask whether it makes sense in context. For example, can a point have a latitude of -125°?
* **Sample output is a guide, not the answer.** Some plots and outputs are left in the lab notebooks to keep you on track!
* **Let us know what's unclear!** We revise the labs every year from student questions and suggestions.
