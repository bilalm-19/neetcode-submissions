class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}  # number -> index
        for idx, num in enumerate(nums):
            need = target - num

            if need in seen:
                return [seen[need], idx]  # smaller (existing) idx first
            seen[num] = idx