# QUESTION:
# Each job has:
# - Job ID
# - Deadline
# - Profit
#
# Every job takes one unit of time.
# A job earns profit only if completed on or before its deadline.
#
# Find:
# 1. Maximum number of jobs that can be completed.
# 2. Maximum profit.
#
# Example:
# Jobs = [
#   (1, 4, 20),
#   (2, 1, 10),
#   (3, 1, 40),
#   (4, 1, 30)
# ]
#
# Output: [2, 60]
#
# APPROACH:
# 1. Sort jobs in descending order of profit.
# 2. Find the maximum deadline.
# 3. Maintain available time slots.
# 4. For every job, schedule it in the latest free slot
#    on or before its deadline.
# 5. Add its profit and increment the job count.


def job_sequencing(jobs: list[tuple[int, int, int]]) -> list[int]:
    """
    Each job is (job_id, deadline, profit).
    Returns [number_of_jobs, maximum_profit].
    """

    if not jobs:
        return [0, 0]

    if any(deadline < 0 for _, deadline, _ in jobs):
        raise ValueError("Deadlines cannot be negative")

    jobs_sorted = sorted(
        jobs,
        key=lambda job: job[2],
        reverse=True
    )

    max_deadline = max(
        deadline for _, deadline, _ in jobs_sorted
    )

    slots = [-1] * (max_deadline + 1)

    jobs_done = 0
    total_profit = 0

    for job_id, deadline, profit in jobs_sorted:

        # Find the latest available slot.
        for slot in range(
            min(deadline, max_deadline),
            0,
            -1
        ):
            if slots[slot] == -1:
                slots[slot] = job_id

                jobs_done += 1
                total_profit += profit

                break

    return [jobs_done, total_profit]


# CODE:
# jobs = [
#     (1, 4, 20),
#     (2, 1, 10),
#     (3, 1, 40),
#     (4, 1, 30)
# ]
#
# print(job_sequencing(jobs))  # [2, 60]
#
# jobs = [
#     (1, 2, 100),
#     (2, 1, 19),
#     (3, 2, 27),
#     (4, 1, 25),
#     (5, 3, 15)
# ]
# print(job_sequencing(jobs))  # [3, 142]


# TIME COMPLEXITY = O(N log N + N * D)
# D = maximum deadline.
#
# SPACE COMPLEXITY = O(D)
# Scheduling slots.
