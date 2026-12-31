class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # count = {}
        # feq = [[] for i in range(len(nums)+1)]
        # res = []

        # for n in nums:
        #     count[n] = count.get(n,0) + 1
        
        # for n, v in count.items():
        #     feq[v].append(n)
        
        # for i in range(len(feq)-1,0,-1):
        #     for j in feq[i]:
        #         res.append(j)
        #         if len(res)==k:
        #             return res
        counts = Counter(nums)

        heap = []
        for val, freq in counts.items():
            if len(heap)<k:
                heapq.heappush(heap,(freq,val))
            elif freq > heap[0][0]:
                heapq.heapreplace(heap,(freq,val))
            
        return [val for freq,val in heap]
