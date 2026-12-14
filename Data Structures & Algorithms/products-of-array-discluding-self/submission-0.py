class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # res = []
        # n = len(nums)
        # for i in range(n):
        #     p = 1 
        #     for j in range (i ,n):
        #         if i != j:
        #             p *= nums[j]
        #     res.append(p)
        # return res
        n = len(nums)
        res = [1]*n
        pref = 1
        for i in range(n):
            res[i] = pref
            pref *= nums[i]
        suff = 1
        for i in range(n-1,-1,-1):
            res[i] *= suff
            suff *= nums[i]
        return res 