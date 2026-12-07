class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = dict()

        for i in range(len(nums)):
            num = nums[i]
            if num in seen:
                return [seen.get(num), i]

            rem = target - num
            seen[rem] = i
            