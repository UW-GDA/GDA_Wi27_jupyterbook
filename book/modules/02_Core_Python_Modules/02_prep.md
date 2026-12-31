# 02: Core python modules - Numpy, Pandas, and Matplotlib

UW Geospatial Data Analysis  
CEE467/CEWA567  
David Shean, Eric Gagliano, Quinn Brencher

Please quickly read through this entire document once, then go back and start tackling the various tasks.

## Overview
This week is our final “flip the classroom” situation with longer interactive reading assignments, yay!! Before class, you will be responsible for reviewing material from external resources. During lecture/lab, we will briefly review some of this material, do some interactive demos, discuss questions and clarify concepts as a class, and then collaboratively work on some problems/exercises to help solidify the concepts.

This week in class:
* Monday: [NumPy and pandas demo](02_demo_numpy_pandas.ipynb), from NumPy arrays through reading a table with pandas
* Wednesday: the rest of the pandas demo, then the [Matplotlib demo](02_demo_matplotlib.ipynb)
* Friday lab: start Lab 2 together

## Reading and Tutorials
This week we are reviewing core Python modules: NumPy, Pandas, and Matplotlib. These are essential for the rest of the course and future data science endeavors (geospatial and otherwise). Most of the geospatial modules we use are built on these packages, so you must be comfortable with the underlying functionality. This review will ensure that we have a common baseline and set of references moving forward. **If you are relatively new to Python and these modules, it is critical that you spend extra time with self-study this week.**

Again, this is intended to be an individual review. Tailor to your needs, and adjust emphasis so you are best using your time outside of class. Even if you’ve been using these tools for many years, it can still be valuable to review, as you will inevitably learn (or re-learn) some new tricks and develop a better grasp of more complex concepts. If this is new, please dedicate the time to explore interactively, don't just skim rendered versions on the web.

As with the previous homework assignments, don’t wait until Friday morning to start.  This material will be much more useful if broken up over several sessions throughout the week - try an hour or two a day.

### Python Data Science Handbook: NumPy, Pandas and Matplotlib (~2 hours for the core list)
Clone Jake VanderPlas' [Python Data Science Handbook](https://github.com/jakevdp/PythonDataScienceHandbook) to the Jupyterhub (you learned how last week) and open the notebooks in its `notebooks` folder. Run the cells, change things, break things. Don't just shift-Enter as quickly as possible.

**Core list (everyone).** These are the notebooks this week's lab leans on:
   * NumPy: `02.02` The Basics of NumPy Arrays, `02.03` ufuncs, `02.04` Aggregations, `02.06` Boolean Arrays and Masks
   * Pandas: `03.01` Introducing Pandas Objects, `03.02` Data Indexing and Selection, `03.03` Operating on Data, `03.08` Aggregation and Grouping
   * Matplotlib: `04.00` General Matplotlib Tips, `04.02` Simple Scatter Plots, `04.05` Histograms, `04.08` Multiple Subplots

**If these packages are new to you**, also do `02.01`, `02.05`, `02.07`, `03.04`, `04.01` and `04.07`. Everything else in chapters 2-4 is optional reference.

**Two things that will trip you up.** The book was written for older versions of these packages:
   * Many notebooks start with `plt.style.use('seaborn-whitegrid')` or `plt.style.use('seaborn-white')`, which fails now, and then later cells fail because the imports in that cell never ran. Change the name to `'seaborn-v0_8-whitegrid'` or `'seaborn-v0_8-white'` and run the cell again.
   * A few other cells fail because a function was renamed or removed. If a cell errors and the fix isn't obvious in a minute, read it and move on. Bring the interesting ones to class.

### (Optional) Official Quickstart/Doc
*Skip any installation instructions*
#### Pandas
* https://pandas.pydata.org/docs/user_guide/10min.html
* https://pandas.pydata.org/Pandas_Cheat_Sheet.pdf
#### Matplotlib
* https://matplotlib.org/stable/users/explain/quick_start.html
* https://matplotlib.org/cheatsheets/cheatsheets.pdf
   * See other handouts: https://github.com/matplotlib/cheatsheets
#### NumPy
* https://numpy.org/doc/stable/user/absolute_beginners.html
* https://numpy.org/doc/stable/user/quickstart.html

## Assignment - *Due before Friday lab*
* Complete the above reading assignments
* Fill out this [feedback form](https://docs.google.com/forms/d/e/1FAIpQLSfHWhCAml7Nj6aJiFCrjXUN3erGPgfGEg7Tpjocq7hYj1SRrg/viewform?usp=publish-editor) about the reading assignment
* Submit last week's lab assignment

## Outlook
You did it! Congrats on getting through the first two weeks of readings. From here on out, reading assignments will be much shorter. And next week we start geospatial data analysis in earnest!
