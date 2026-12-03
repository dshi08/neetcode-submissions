class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}
        for num in nums:
            if num in seen:
                seen[num] += 1
            else:
                seen[num] = 1
        most_freq = []
        for i in range(0,k):
            max_key = max(seen, key=seen.get)
            most_freq.append(max_key)
            del seen[max_key]
        return most_freq



