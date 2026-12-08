class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        arr = [[] for _ in range(len(nums) + 1)]
        valueMap = {}

        for num in nums:
            valueMap[num] = valueMap.get(num, 0) + 1

        for key, value in valueMap.items():
            arr[value].append(key)

        res = []
        for i in range(len(arr) - 1, 0, -1):
            while arr[i]:
                res.append(arr[i].pop())
                if len(res) == k:
                    return res


        

        