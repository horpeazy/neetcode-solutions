class Solution:
    def countBits(self, n: int) -> List[int]:
        nums = [i for i in range(n + 1)]
        res = [0 for _ in range(n + 1)]

        for i in range(len(nums)):
            num = nums[i]
            count = 0
            while num > 0:
                count += num % 2
                num = num >> 1

            res[i] = count

        return res
        