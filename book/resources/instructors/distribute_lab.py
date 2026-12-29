#!/usr/bin/env python3
"""Distribute lab assignment repositories to students in a GitHub organization.

This script can:

  invite    invite each student in a roster to join the organization (and, with
            --student-team, the student team, which can read the solutions)
  create    for each student, create a private copy of a "starter code" template
            repository, named <template>-<username>, give the student write access
            to it (and, with --admin-team, the instructor team as well), add a
            `feedback` branch that marks the starting point of the assignment, and
            open a "Feedback" pull request that compares the student's work to
            that starting point, for review with ReviewNB
  feedback  open the "Feedback" pull request in any student repository that does
            not have one yet (for example, after an interrupted create); with
            --admin-team, also give the instructor team access to each repository

Requirements: Python 3.9+ and the GitHub CLI (https://cli.github.com), logged in
(`gh auth login`) as an owner of the organization.

The roster is a CSV file with one row per student and a column of GitHub usernames
(for example, the responses exported from the background questionnaire), or a plain
text file with one username per line. Keep the roster out of public repositories.
Only invite needs it. create and feedback take their students from the members of
the student team (--student-team), so students who have not accepted their
invitation yet are left out, and are listed so you can remind them. Members of the
instructor team (--admin-team) who are also in the student team are left out too.
To work on a few students only, give create or feedback a roster instead.

Examples:

  python distribute_lab.py invite roster.csv --student-team gda_w2027_students
  python distribute_lab.py create 02_NumPy_Pandas_Matplotlib --student-team gda_w2027_students --admin-team gda_w2027_admin
  python distribute_lab.py feedback 02_NumPy_Pandas_Matplotlib --student-team gda_w2027_students
  python distribute_lab.py create 02_NumPy_Pandas_Matplotlib late_adds.txt --admin-team gda_w2027_admin

Add --dry-run to any command to print what would be done without changing anything.
Every command is safe to run again: steps that are already done are skipped.
"""

import argparse
import csv
import json
import re
import subprocess
import sys
import time

USERNAME_RE = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$")


def read_roster(path, column=None):
    """Return the list of GitHub usernames in a CSV or plain text roster."""
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = [row for row in csv.reader(f) if any(cell.strip() for cell in row)]
    if not rows:
        sys.exit(f"{path} is empty")

    header = [cell.strip() for cell in rows[0]]
    if column is not None:
        matches = [i for i, name in enumerate(header) if name == column]
        if not matches:
            sys.exit(f'No column named "{column}" in {path}. Columns: {header}')
        index, values = matches[0], rows[1:]
    else:
        matches = [i for i, name in enumerate(header) if "github" in name.lower()]
        if len(matches) == 1:
            index, values = matches[0], rows[1:]
        elif len(matches) > 1:
            sys.exit(f"More than one column mentions GitHub in {path}: use --column to pick one")
        elif len(header) == 1:
            # plain list of usernames, no header
            index, values = 0, rows
        else:
            sys.exit(f"Could not find a GitHub username column in {path}: use --column")

    usernames, seen = [], set()
    for row in values:
        raw = row[index].strip() if index < len(row) else ""
        if not raw:
            continue
        # accept "@name" and "https://github.com/name" as well as "name"
        name = raw.rstrip("/").split("/")[-1].lstrip("@").strip()
        if not USERNAME_RE.match(name):
            print(f'  skipping "{raw}": not a valid GitHub username', file=sys.stderr)
            continue
        if name.lower() not in seen:
            seen.add(name.lower())
            usernames.append(name)
    return usernames


class GitHub:
    """Minimal wrapper around the `gh` command line tool."""

    def __init__(self, dry_run=False):
        self.dry_run = dry_run

    def _run(self, args, body=None):
        if body is not None:
            # send the request body as JSON on standard input
            args = [*args, "--input", "-"]
        return subprocess.run(["gh", *args], capture_output=True, text=True,
                              input=None if body is None else json.dumps(body))

    def get(self, endpoint):
        """GET an API endpoint. Returns parsed JSON, or None if it does not exist."""
        result = self._run(["api", endpoint])
        if result.returncode != 0:
            if "404" in result.stderr or "Not Found" in result.stderr:
                return None
            if "Git Repository is empty" in result.stderr:
                # a repository made from a template has no commits for its first few seconds
                return None
            sys.exit(f"gh api {endpoint} failed:\n{result.stderr.strip()}")
        return json.loads(result.stdout) if result.stdout.strip() else {}

    def list(self, endpoint, field="login"):
        """GET every page of an API endpoint that returns a list; return one field of each item."""
        result = self._run(["api", "--paginate", endpoint, "--jq", f".[].{field}"])
        if result.returncode != 0:
            sys.exit(f"gh api {endpoint} failed:\n{result.stderr.strip()}")
        return [line.strip() for line in result.stdout.splitlines() if line.strip()]

    def change(self, description, args, body=None):
        """Run a command that changes something on GitHub (or print it for --dry-run).

        Returns the parsed JSON reply ({} if there is none), or None on failure.
        """
        if self.dry_run:
            print(f"    would {description}: gh {' '.join(args)}")
            return {}
        result = self._run(args, body)
        if result.returncode != 0:
            print(f"    FAILED to {description}:\n      {result.stderr.strip()}", file=sys.stderr)
            return None
        print(f"    {description}: done")
        try:
            return json.loads(result.stdout) if result.stdout.strip() else {}
        except json.JSONDecodeError:
            return {}


def invite(gh, org, usernames, team=None):
    if team is not None and gh.get(f"orgs/{org}/teams/{team}") is None:
        sys.exit(f"Team {team} not found in {org}: create it first, or check the spelling")
    for user in usernames:
        print(f"{user}")
        if team is None:
            # invites the student to the organization
            endpoint, target = f"orgs/{org}/memberships/{user}", org
        else:
            # adds the student to the team, inviting them to the organization if needed
            endpoint, target = f"orgs/{org}/teams/{team}/memberships/{user}", f"{org}/{team}"
        membership = gh.get(endpoint)
        if membership is not None:
            print(f"    already {membership.get('state', 'a member')} in {target}")
            continue
        gh.change(f"invite {user} to {target}", ["api", "-X", "PUT", endpoint, "-f", "role=member"])


def team_students(gh, org, student_team, admin_team=None):
    """GitHub usernames of the students: the members of the student team."""
    check_team(gh, org, student_team)
    members = gh.list(f"orgs/{org}/teams/{student_team}/members?per_page=100")
    if admin_team is not None:
        check_team(gh, org, admin_team)
        admins = {name.lower() for name in gh.list(f"orgs/{org}/teams/{admin_team}/members?per_page=100")}
        skipped = [name for name in members if name.lower() in admins]
        if skipped:
            print(f"Leaving out members of {admin_team}: {', '.join(skipped)}")
        members = [name for name in members if name.lower() not in admins]
    pending = gh.list(f"orgs/{org}/teams/{student_team}/invitations?per_page=100")
    print(f"{len(members)} students in the {student_team} team")
    if pending:
        print(f"{len(pending)} invited but not yet accepted (no repository until they accept): "
              f"{', '.join(pending)}")
    return members


def give_team_access(gh, org, repo, team):
    """Give the instructor team write access to a student repository, unless it has it."""
    endpoint = f"orgs/{org}/teams/{team}/repos/{repo}"
    if gh.get(endpoint) is not None:
        print(f"    {team} team already has access")
        return
    gh.change(f"give the {team} team write access",
              ["api", "-X", "PUT", endpoint, "-f", "permission=push"])


def check_team(gh, org, team):
    if team is not None and gh.get(f"orgs/{org}/teams/{team}") is None:
        sys.exit(f"Team {team} not found in {org}: create it first, or check the spelling")


def wait_for_default_branch(gh, repo, timeout=90):
    """A repository made from a template is filled in a few seconds after it is created."""
    deadline = time.time() + timeout
    while time.time() < deadline:
        info = gh.get(f"repos/{repo}")
        if info:
            ref = gh.get(f"repos/{repo}/git/ref/heads/{info['default_branch']}")
            if ref:
                return info["default_branch"], ref["object"]["sha"]
        time.sleep(3)
    return None, None


def create(gh, org, template, usernames, feedback_branch, admin_team=None):
    check_team(gh, org, admin_team)
    template_info = gh.get(f"repos/{org}/{template}")
    if template_info is None:
        sys.exit(f"Starter code repository {org}/{template} not found")
    if not template_info.get("is_template"):
        sys.exit(f'{org}/{template} is not a template: check "Template repository" in its Settings')

    for user in usernames:
        repo = f"{org}/{template}-{user}"
        print(f"{repo}")

        if gh.get(f"repos/{repo}") is None:
            created = gh.change(
                "create private repository from template",
                ["repo", "create", repo, "--private", "--template", f"{org}/{template}"],
            )
            if created is None:
                continue
        else:
            print("    repository already exists")

        gh.change(
            f"give {user} write access",
            ["api", "-X", "PUT", f"repos/{repo}/collaborators/{user}", "-f", "permission=push"],
        )
        if admin_team is not None:
            give_team_access(gh, org, repo, admin_team)

        if gh.dry_run:
            print(f"    would add a {feedback_branch} branch at the first commit "
                  "and open the Feedback pull request")
            continue
        if gh.get(f"repos/{repo}/git/ref/heads/{feedback_branch}") is not None:
            print(f"    {feedback_branch} branch already exists")
        else:
            branch, sha = wait_for_default_branch(gh, repo)
            if sha is None:
                print("    FAILED: the new repository has no commits yet; run this command again",
                      file=sys.stderr)
                continue
            added = gh.change(
                f"add {feedback_branch} branch at the starting point of the assignment",
                ["api", "-X", "POST", f"repos/{repo}/git/refs",
                 "-f", f"ref=refs/heads/{feedback_branch}", "-f", f"sha={sha}"],
            )
            if added is None:
                continue
        open_feedback_pull_request(gh, repo, feedback_branch)


def open_feedback_pull_request(gh, repo, feedback_branch):
    """Open the Feedback pull request of a student repository, unless it exists.

    GitHub only opens a pull request between two branches that differ. A new
    repository has nothing to compare yet, so a commit that changes no files is
    added to the default branch first.
    """
    info = gh.get(f"repos/{repo}")
    if info is None:
        print("    repository not found: run the create command first")
        return
    head = info["default_branch"]

    if gh.get(f"repos/{repo}/git/ref/heads/{feedback_branch}") is None:
        print(f"    no {feedback_branch} branch: run the create command first")
        return

    pulls = gh.get(f"repos/{repo}/pulls?state=all&base={feedback_branch}")
    if pulls:
        print(f"    feedback pull request already exists: {pulls[0]['html_url']}")
        return

    comparison = gh.get(f"repos/{repo}/compare/{feedback_branch}...{head}")
    if not comparison or comparison.get("ahead_by", 0) == 0:
        if gh.dry_run:
            print(f"    would add a commit without file changes to {head}")
        else:
            tip = gh.get(f"repos/{repo}/git/ref/heads/{head}")["object"]["sha"]
            tree = gh.get(f"repos/{repo}/git/commits/{tip}")["tree"]["sha"]
            commit = gh.change(
                "create a commit without file changes",
                ["api", "-X", "POST", f"repos/{repo}/git/commits"],
                body={"message": "Start of assignment", "tree": tree, "parents": [tip]},
            )
            if not commit or "sha" not in commit:
                return
            moved = gh.change(
                f"add it to {head}",
                ["api", "-X", "PATCH", f"repos/{repo}/git/refs/heads/{head}",
                 "-f", f"sha={commit['sha']}"],
            )
            if moved is None:
                return

    gh.change(
        "open Feedback pull request",
        ["api", "-X", "POST", f"repos/{repo}/pulls",
         "-f", "title=Feedback",
         "-f", f"head={head}",
         "-f", f"base={feedback_branch}",
         "-f", "body=This pull request shows everything you change from the start of the "
               "assignment. Your instructor will leave comments and feedback here. "
               "Merge it when you have reviewed the feedback."],
    )


def feedback(gh, org, template, usernames, feedback_branch, admin_team=None):
    check_team(gh, org, admin_team)
    for user in usernames:
        repo = f"{org}/{template}-{user}"
        print(repo)
        if admin_team is not None and gh.get(f"repos/{repo}") is not None:
            give_team_access(gh, org, repo, admin_team)
        open_feedback_pull_request(gh, repo, feedback_branch)


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--org", default="UW-GDA", help="GitHub organization (default: UW-GDA)")
    common.add_argument("--column", help="name of the roster column that holds GitHub usernames")
    common.add_argument("--dry-run", action="store_true", help="print what would be done, change nothing")
    with_branch = argparse.ArgumentParser(add_help=False)
    with_branch.add_argument("--feedback-branch", default="feedback", help="name of the feedback branch")
    with_branch.add_argument("--student-team", help="slug of the student team: its members get a "
                             "repository, e.g. gda_w2027_students (instead of a roster)")
    with_branch.add_argument("--admin-team", help="slug of the instructor team to give write access "
                             "to each student repository, e.g. gda_w2027_admin")

    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("invite", parents=[common], help="invite students to the organization")
    p.add_argument("roster")
    p.add_argument("--student-team", help="slug of a team to add the students to, e.g. gda_w2027_students")
    p = sub.add_parser("create", parents=[common, with_branch], help="create a repository for each student")
    p.add_argument("template", help="name of the starter code (template) repository")
    p.add_argument("roster", nargs="?", help="roster file, to use instead of --student-team")
    p = sub.add_parser("feedback", parents=[common, with_branch], help="open Feedback pull requests")
    p.add_argument("template", help="name of the starter code (template) repository")
    p.add_argument("roster", nargs="?", help="roster file, to use instead of --student-team")
    args = parser.parse_args()

    gh = GitHub(dry_run=args.dry_run)
    if args.command != "invite" and (args.roster is None) == (args.student_team is None):
        parser.error("give either --student-team or a roster file (not both)")
    if args.roster is not None:
        usernames = read_roster(args.roster, args.column)
        print(f"{len(usernames)} students in {args.roster}")
    else:
        usernames = team_students(gh, args.org, args.student_team, args.admin_team)

    if args.command == "invite":
        invite(gh, args.org, usernames, args.student_team)
    elif args.command == "create":
        create(gh, args.org, args.template, usernames, args.feedback_branch, args.admin_team)
    elif args.command == "feedback":
        feedback(gh, args.org, args.template, usernames, args.feedback_branch, args.admin_team)


if __name__ == "__main__":
    main()
