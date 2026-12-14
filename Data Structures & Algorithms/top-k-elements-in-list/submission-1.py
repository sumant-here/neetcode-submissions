# from collections import Counter
# import heapq

class Solution:
    def topKFrequent(self, nums, k):
        # # Count frequency of each number
        # count = Counter(nums)

        # # Min heap
        # heap = []

        # for num, freq in count.items():
        #     heapq.heappush(heap, (freq, num))

        #     # Keep only k elements
        #     if len(heap) > k:
        #         heapq.heappop(heap)

        # # Extract elements
        # result = []

        # while heap:
        #     freq, num = heapq.heappop(heap)
        #     result.append(num)

        # return result
        freq = {}
        for num in nums:
            freq[num] = freq.get(num,0)+1
        bucket = [[] for _ in range(len(nums)+1)]
        for num,count in freq.items():
            bucket[count].append(num)
        result = []
        for i in range(len(nums),0,-1):
            for num in bucket[i]:
                result.append(num)
                if len(result) == k:
                    return result

        