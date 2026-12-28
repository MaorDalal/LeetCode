class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        bag = set(nums)
        best = 0

        for n in bag:
            if n - 1 not in bag:  # nothing before n, so a run starts here
                length = 1
                while n + length in bag:
                    length += 1
                best = max(best, length)

        return best
