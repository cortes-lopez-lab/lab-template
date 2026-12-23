# Cortés López Lab • analysis project

Replace this heading with the question your project addresses. Keep one repository per project so the next researcher can take over.

| Project detail | Fill in |
|---|---|
| Project lead and reviewer | Names or institutional handles |
| OpenProject | Link to the project page and current work package |
| First result | One panel or table and a test for completion |
| Approved storage | Access request route and dataset release ID |
| Environment | Versioned environment file or container digest |
| Run | Exact command, working directory and expected output |
| Related records | eLabFTW experiment or protocol ID where relevant |

## Try a handover in two minutes

From the repository root, run the following with Python 3.9 or newer. It uses synthetic counts and the standard library only.

```sh
python3 src/summary.py
```

Check that outputs/summary.csv matches examples/expected.csv. Record the Git revision with `git rev-parse HEAD` after the code has been committed. In GitLab, open the revision and copy its permanent link into the OpenProject task.

## For each result

1. Agree on the review question in OpenProject. Use a short branch name such as wp-123-summary.
2. Keep code, environment definitions and synthetic tests here. Keep research data and outputs in approved storage. Check staged changes for identifiers, paths, credentials and notebook output.
3. Copy docs/result.md for each figure or table. Link the exact code revision, inputs and output from OpenProject.
4. Ask a colleague to follow the instructions. Record what worked and the first missing step. Use docs/handover.md before transferring ownership.

Public releases require a separate review of data rights, licences, author approvals and repository history.
