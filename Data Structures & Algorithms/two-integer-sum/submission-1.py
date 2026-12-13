class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # nums.sort()
        # res = []
        # for i in range(len(nums)-1):
        #     j = i + 1
        #     a , b = nums[i] , nums[j]

        #     if a + b == target:
        #         return [i,j]
        #     elif a + b < target:
        #         j += 1
        #     else:
        #         continue
        # return None
        # n = len(nums)
        # for i in range(n ):
        #     for j in range(i+1,n):
        #         if nums[i] + nums[j] == target:
        #             return [i,j]
        # return []
        # arr = [ ]
        # for i in range(len(nums)):
        #     arr.append((nums[i],i))
        # arr.sort()
        # l = 0 
        # r = len(arr) -1
        mapi = {}
        for i , n in enumerate(nums):
            diff = target - n 
            if diff in mapi:
                return [mapi[diff],i]
            mapi[n] = i 
        return 
