"""
Job Scheduling - Minimize Total Completion Time (SRPT Algorithm)
CSCE500 - Algorithm Design & Analysis - Spring 2026

Preemptive scheduling: at each moment, process the job with shortest remaining
processing time among all released jobs. Optimal for minimizing sum(C_j).
Time complexity: O(n log n)
"""

import heapq


def main():
    n = int(input())
    jobs = [tuple(map(int, input().split())) for _ in range(n)]
    jobs.sort(key=lambda x: x[0])  # Sort by release time

    heap = []  # Min-heap of remaining processing times
    current_time = 0
    total_completion = 0
    i = 0  # Index of next job to release

    while i < n or heap:
        # Add all jobs that have been released by current_time
        while i < n and jobs[i][0] <= current_time:
            heapq.heappush(heap, jobs[i][1])
            i += 1

        if not heap:
            # Jump to next release time
            current_time = jobs[i][0]
            continue

        # Process job with shortest remaining time
        remaining = heapq.heappop(heap)

        if i < n:
            next_release = jobs[i][0]
            span = next_release - current_time

            if span >= remaining:
                # Complete job before next release
                current_time += remaining
                total_completion += current_time
            else:
                # Preempt: process until next release, resume later
                current_time = next_release
                heapq.heappush(heap, remaining - span)
        else:
            # No more jobs to release, complete this one
            current_time += remaining
            total_completion += current_time

    print(total_completion)


if __name__ == "__main__":
    main()
