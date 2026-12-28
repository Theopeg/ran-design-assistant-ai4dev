# Bugs found and fixed

What went wrong while building the agent, how it was found, and the fix.
The code in the last column is the git commit.

| # | Problem | How it was found | Fix | Commit |
| --- | --- | --- | --- | --- |
| 1 | Asked about "AAU" antennas, the LLM searched for "AAU" and found 0. The real name is ANT-AAU. | Trying real questions | The tool description lists the exact band and antenna names | 6ab7b3f |
| 2 | "Fix the tilt of ST-12" was not clearly refused, and the violation was not shown. | Test 7 | One line in each prompt: check the rules, say that designs cannot be changed | dc4f96b |
| 3 | The explain step could not see which filters were used, so it could not notice a wrong search. | Project review | The search result now includes its filters | c791814 |
| 4 | "Height at least 25 m" could only be searched as "above 25": 5 stations instead of 8. | Project review | New operators `>=` and `<=`, with 2 tests | 26886bf |
| 5 | "Stations with 3 antennas" could only be searched by cell number: 11 stations instead of 8. | Project review | New field `cells_in_station`, with a test | 03a1a0e |
| 6 | "Stations with both C-band and L700" gave 0 instead of 8. | Project review | The search stays simple. The assistant says it cannot answer | a093e23 |

## Known limits

- The search cannot combine two bands of a station, or find stations without a band.

## What we learned

- The most dangerous bugs gave no error. They gave a wrong number that looked right.
- An honest "I can't answer" is better than a wrong 0.