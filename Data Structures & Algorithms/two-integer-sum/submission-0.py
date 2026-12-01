class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = dict()

        for i in range(len(nums)):
            alt = target - nums[i]
            if alt in seen:
                return [seen.get(alt), i]

            seen[nums[i]] = i
        