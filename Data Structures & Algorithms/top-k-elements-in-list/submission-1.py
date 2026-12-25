class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_map = dict()

        for num in nums:
            if num not in freq_map:
                freq_map[num] = 1
            else:
                freq_map[num] += 1

        heap = []
        for num, freq in freq_map.items():
            heapq.heappush(heap, (-freq, num))

        result = []
        for i in range(k):
            result.append(heapq.heappop(heap)[1])
        return result