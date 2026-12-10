class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        seen = set()
        longest = 0

        for num in nums:
            if (num - 1) not in numSet and num not in seen:
                length = 0
                while (num + length) in numSet:
                    seen.add(num + length)
                    length += 1

                longest = max(longest, length)

        return longest
        
        