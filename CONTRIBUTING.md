# How we work together

Six people work in this repository. These rules keep the work fair and stop us from breaking each other's parts.

## The rules

1. Every issue is assigned to its owner, with a note that says which issues must be complete first. Do the issue only when they are complete.
2. One issue, one branch, one pull request.
3. Never push to `main`. Every change goes through a pull request. GitHub does not block a push to `main` in a free private repository, so this rule depends on all of us.
4. Your review buddy approves and merges your pull request. If your buddy is not available, the Lead does it.
5. The pull request description says `Closes #N` and shows a screenshot or a short screen recording of the result.
6. Use the names in [docs/NAMING.md](docs/NAMING.md), and change only the files that your role owns. If you use an AI agent, paste the text from section 5 of that file first.
7. If you are stuck for two hours, write in the issue and mention your buddy. If an issue does not move for half a day, the Lead can give it to someone else. We have only four days.

## Roles and buddies

| Role | Member | Issues | Review buddy |
|---|---|---|---|
| Lead | @Codex-Crusader | #2, #8, #20, #21, #22 | MoveIt (@Aayushhh4518) |
| Chassis | @Ayankazi09 | #3, #4, #7, #23 | Arm (@Mandar444) |
| Arm | @Mandar444 | #5, #10, #16 | Chassis (@Ayankazi09) |
| Sim | @darkironman | #6, #9, #18 | Nav (@Warrior-M13) |
| Nav | @Warrior-M13 | #11, #12, #13, #19 | Sim (@darkironman) |
| MoveIt | @Aayushhh4518 | #14, #15, #17 | Lead (@Codex-Crusader) |

Issue #1 belongs to everyone. Your buddy reviews your pull requests, and you review theirs. If your buddy does not answer within two hours, any other member can review.

The day for each issue is its milestone. The schedule is in section 7 of [docs/PLAN.md](docs/PLAN.md).

## How the issues are linked

Most issues depend on other issues. For example, the robot cannot drive in Gazebo (#8) before the robot model exists (#7).

- Each issue lists its prerequisites under "Relationships" in the right sidebar, as "Blocked by". The note in each issue repeats this list.
- When the last prerequisite of an issue is closed, a bot adds the `ready` label, assigns the owner, and writes a comment in the issue.
- While you wait, you can prepare your code on your own branch with the shared names and stand-ins from section 6 of [docs/NAMING.md](docs/NAMING.md).

To see your work, open the Issues tab and filter by your role label, for example `label:"role: nav"`.

## Steps for one issue

This example is for issue #12. Change the number and the name for your issue.

1. Get the newest `main`:

   ```bash
   cd ~/mobile-manipulator-ros2
   git checkout main
   git pull
   ```

2. Make a branch. Start the name with the issue number:

   ```bash
   git checkout -b 12-nav2-on-saved-map
   ```

3. Do the work. Build and test it:

   ```bash
   colcon build --symlink-install
   source install/setup.bash
   ```

4. Save your work in small commits. Each commit message says what the change does, for example "Add Nav2 parameters for the saved map":

   ```bash
   git add src/mm_navigation
   git commit -m "Add Nav2 parameters for the saved map"
   ```

5. Send the branch to GitHub and open a pull request:

   ```bash
   git push -u origin 12-nav2-on-saved-map
   gh pr create --fill
   ```

6. In the pull request, write `Closes #12`, add your screenshot or video, and ask your buddy for a review.
7. If your buddy asks for changes, make them, then commit and push again. The pull request updates by itself.
8. Do not merge your own pull request. After the approval, your buddy merges it with "Squash and merge". If your buddy is not available, the Lead merges it. GitHub then closes the issue.

If `git pull` or the merge shows a conflict that you do not understand, stop and ask in the issue. Do not delete other people's work to make the conflict go away.

## How to review

When your buddy asks for a review:

1. Get the branch: `gh pr checkout 12`.
2. Build it with `colcon build --symlink-install`. The build must pass.
3. Run the steps in the "How to test" part of the pull request. The result must match the screenshot or the video.
4. Make sure that the pull request has no `build/`, `install/`, or `log/` folders.
5. Approve and merge with "Squash and merge", or write what is wrong in a comment.

## Done means

An issue is done when all of these are true:

- Every box in "Done when" in the issue is ticked.
- The pull request is merged into `main`.
- Someone other than the author ran it once.

## Credit

The work is shared so that everyone has a part to show and a part to explain in the viva.

- Every member owns three or four issues, has their name on them, and writes the report section about them.
- The report has a contribution table. The Lead makes it from the closed issues and the merged pull requests of each member. GitHub also shows this under Insights, then Contributors.
- Every member does one of the six final test runs in issue #22.
- Helping someone else does not take their credit. If you pair on an issue, write both names in the pull request.

## Daily check-in

Every evening, for 15 minutes, every member says three things: what they finished, what they do next, and where they are stuck. The Lead writes the result as a comment in issue #24, which is pinned at the top of the issue list.

## Do not commit

- The `build/`, `install/`, and `log/` folders. The `.gitignore` file already skips them.
- Files bigger than 50 MB, such as videos. Put the demo video in a shared drive and link it.
- Passwords, tokens, or your personal details.
