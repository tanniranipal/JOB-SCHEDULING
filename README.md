# Job Scheduling - Minimize Total Completion Time

CSCE500 – Algorithm Design & Analysis – Spring 2026 (Project 2)

## Algorithm

**SRPT (Shortest Remaining Processing Time)** – At each moment, process the job with the smallest remaining processing time among all released jobs. This is optimal for minimizing ∑C_j with preemptive scheduling.

**Time complexity:** O(n log n)  
**Space complexity:** O(n)

## Usage

```bash
# From console (type input manually)
python job_scheduling.py

# From file (Bash / Linux / Mac / cmd)
python job_scheduling.py < example_input.txt
```

**On Windows PowerShell:** `<` is not supported. Use instead:
```powershell
Get-Content example_input.txt | python job_scheduling.py
```

## Input Format

- Line 1: `n` (number of jobs)
- Lines 2 to n+1: `r p` (release time and processing time for each job)

## Output

Single line: total completion time of the optimum schedule.

## Example

**Input** (`example_input.txt`):
```
5
0 20
5 15
10 10
15 25
20 30
```

**Output:** The total completion time of the optimal schedule.
