
# QUESTION:
# Count the number of Longest Increasing Subsequences.
# The subsequences must be strictly increasing.

# APPROACH:
# 1. Track LIS length ending at every index.
# 2. Track how many LIS sequences end at every index.
# 3. Sum counts for all endpoints having global maximum length.


def find_number_of_lis(nums: list[int]) -> int:
    n = len(nums)

    if n == 0:
        return 0

    length = [1] * n
    count = [1] * n

    for i in range(n):
        for previous in range(i):

            if nums[previous] < nums[i]:

                new_length = length[previous] + 1

                if new_length > length[i]:
                    length[i] = new_length
                    count[i] = count[previous]

                elif new_length == length[i]:
                    count[i] += count[previous]

    longest = max(length)

    answer = sum(
        count[i]
        for i in range(n)
        if length[i] == longest
    )

    return answer


# CODE:
if __name__ == "__main__":
    nums = [1, 3, 5, 4, 7]

    print(find_number_of_lis(nums))
    # Expected output: 2

    nums = [2, 2, 2, 2, 2]

    print(find_number_of_lis(nums))
    # Expected output: 5


# TIME COMPLEXITY: O(n^2)
# SPACE COMPLEXITY: O(n)
