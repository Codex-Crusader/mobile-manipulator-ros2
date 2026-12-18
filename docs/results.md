# Results of the final test runs

Issue #22. All six runs are from 18 December 2026, on the laptop of the Lead (@Codex-Crusader), with the code of the main branch. Each run started with a new simulation.

The plan was one run by each member on their own laptop. There was no time for this on the last day. A member who does a run adds a row to the table "Runs by other members".

The demo video is one full run: [mobile-manipulator-demo.mp4](https://github.com/Codex-Crusader/mobile-manipulator-ros2/releases/download/v1.1/mobile-manipulator-demo.mp4).

## Six runs of the full mission

| Run | End time | System ready | Mission | Steps done | Cube (x, y) at the end | Robot distance from home | Result |
|---|---|---|---|---|---|---|---|
| 1 | 10:22 | 16 s | 86 s | 7 of 7 | 1.51, 1.62 | 0.14 m | Success |
| 2 | 10:24 | 17 s | 82 s | 7 of 7 | 1.49, 1.57 | 0.14 m | Success |
| 3 | 10:26 | 17 s | 87 s | 7 of 7 | 1.47, 1.58 | 0.20 m | Success |
| 4 | 10:27 | 17 s | 85 s | 7 of 7 | 1.55, 1.57 | 0.20 m | Success |
| 5 | 10:29 | 17 s | 83 s | 7 of 7 | 1.50, 1.52 | 0.19 m | Success |
| 6 | 10:32 | 17 s | 180 s | 0 of 7 | on the table | 0.00 m | Failed: waited forever at the start |

After the fix of run 6 (pull request #61):

| Run | End time | System ready | Mission | Steps done | Cube (x, y) at the end | Robot distance from home | Result |
|---|---|---|---|---|---|---|---|
| 7 | 10:41 | 17 s | 81 s | 7 of 7 | 1.54, 1.59 | 0.16 m | Success |
| 8 | 10:42 | 17 s | 77 s | 7 of 7 | 1.55, 1.53 | 0.16 m | Success |

We did six final runs of the full mission. 5 of 6 runs succeeded. One run stopped before the first step, because the program waited forever for a lost answer of a ROS service. We fixed this (pull request #61). After the fix, 2 of 2 more runs and the run of the demo video succeeded. One mission takes 77 to 87 s. In each successful run, the cube was inside the drop-off zone and the robot was in the home zone. The drop-off zone covers x and y from 1.2 to 2.4 m. The home zone covers 0.65 m on each side of the start position. The positions are the real positions in Gazebo.

### The cube was pushed, and the fix

In runs 1 to 8, the robot pushed the cube about 37 cm when it turned away from it. The cube stayed inside the drop-off zone, so the check above did not show this fault. We saw it in the first demo video, and we measured it in one more run with the old code.

The robot turns around a point in front of its center, so its body swings over the place in front of it. Now the mission has one more step: the robot drives straight back 0.5 m before it turns. These five runs are with the fix:

| Run | Steps 1 to 8 | Steps done | Cube (x, y) at the end | Cube pushed after the release | Robot distance from home | Result |
|---|---|---|---|---|---|---|
| 9 | 94 s | 8 of 8 | 1.55, 1.96 | 0 cm | 0.12 m | Success |
| 10 | 114 s | 8 of 8 | 1.54, 1.95 | 0 cm | 0.12 m | Success |
| 11 | 99 s | 8 of 8 | 1.49, 1.93 | 0 cm | 0.11 m | Success |
| 12 | 98 s | 8 of 8 | 1.53, 1.96 | 0 cm | 0.27 m | Success |
| 13 | 93 s | 8 of 8 | 1.53, 1.91 | 0 cm | 0.14 m | Success |

Run 10 is the run in the demo video. Two simulations ran at the same time in these tests.

## Runs by other members

| Member | Date | Laptop | Result |
|---|---|---|---|

## Tests of each part

| Issue | Test | Result |
|---|---|---|
| #12 | Five goals in the room | 5 of 5 reached |
| #12 | Drive around obstacle 1 and back, with a box in the way that is not on the map | Both goals reached. Smallest gap: 0.48 m to the box, 0.24 m to obstacle 1 |
| #13 | `go_to_places` three times in a row | 3 of 3 |
| #15 | All arm and gripper poses in Gazebo with MoveIt | 8 of 8 |
| #16 | Lift the cube and drive 1 m in 11 s | The cube stayed in the gripper |
| #17 | Pick and place three times in a row | 3 of 3 |
| #18 | Detector with the cube in view, two distances | Error less than 1 cm |
| #18 | Detector with no cube in view, four views | No false detection |
| #19 | Approach from five start positions | 5 of 5, error less than 1 cm |
| #20 | Start of the whole system | 6 of 6, ready after 16 to 17 s |
| #21 | Start of the mission program after the fix | 24 of 24 |

## Known problems

- **Nav2 sometimes does not start when the laptop has a very high load.** This occurred in two tests with several simulations at the same time. It never occurred with one simulation. Stop the launch file and start it again.
- **The position in the map is not exact.** After a drive, it differs from the real position by 0.05 to 0.3 m, because the wheels slip in turns: the robot turns around a point about 0.14 m in front of its center, and the odometry does not see this. The camera approach corrects this at the table. The drop-off zone is large enough.
- **The robot can touch an obstacle or a wall in a narrow space.** This occurred in one test with a goal behind obstacle 2, where the free space is only 1.1 m wide. The cause is the position error above. The mission does not drive there.
- **The arm cannot reach the floor.** The robot drops the cube from about 0.17 m, so the cube can roll a short distance.
- **The launch file prints some error messages that do no harm.** Pull request #59 has the list.
