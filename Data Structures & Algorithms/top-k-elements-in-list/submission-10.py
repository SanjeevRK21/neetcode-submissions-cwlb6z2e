class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        case = {}
        for i in nums:
            case[i] = 1 + case.get(i, 0)

        freq = []

        for a, v in case.items():
            heapq.heappush(freq, (v,a))
            if len(freq)>k:
                heapq.heappop(freq)

        result = []

        for i in range(k):
            result.append(heapq.heappop(freq)[1])

        #for i in freq:
        #    result.append(heapq.heappop(freq)[1])

        return result