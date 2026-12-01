class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        res.append([])

        for i in range(len(nums)):
            for j in range(len(res)):
                subset = res[j] + [nums[i]]
                res.append(subset)

        return res
        