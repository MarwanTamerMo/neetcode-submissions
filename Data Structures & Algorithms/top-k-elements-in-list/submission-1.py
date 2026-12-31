class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        frequency = {}
        buckets = [[] for i in range(len(nums) + 1)]

        for num in nums:
            frequency[num] = frequency.get(num, 0) + 1

        for num, count in frequency.items():
            buckets[count].append(num)

        result = []
        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                result.append(num)
                if len(result) == k:
                    return result
