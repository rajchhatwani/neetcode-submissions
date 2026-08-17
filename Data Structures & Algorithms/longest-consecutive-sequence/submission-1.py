class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        longest = 0
        for e in nums:
            if e-1 not in num_set:
                length = 0
                while e + length in num_set:
                    length += 1
                longest = max(length, longest)
        return longest