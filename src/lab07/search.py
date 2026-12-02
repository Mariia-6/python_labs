def linear_search(nums: list[int], x: int) -> int:
    for idx, val in enumerate(nums):
        if val == x:
            return idx
    return -1


def binary_search(sorted_nums: list[int], x: int) -> int:
    lo = 0
    hi = len(sorted_nums) - 1

    while lo <= hi:
        mid = (lo + hi) // 2
        if sorted_nums[mid] == x:
            return mid
        elif sorted_nums[mid] < x:
            lo = mid + 1
        else:
            hi = mid - 1

    return -1


def two_sum_brute(nums: list[int], target: int) -> tuple[int, int] | None:
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                return (i, j)
    return None


def two_sum_fast(nums: list[int], target: int) -> tuple[int, int] | None:
    seen: dict[int, int] = {}
    for idx, num in enumerate(nums):
        need = target - num
        if need in seen:
            return (seen[need], idx)
        if num not in seen:
            seen[num] = idx
    return None
