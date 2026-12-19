class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hash_map = {}
        for i, a in enumerate(nums):
            complement = target - a
            if complement in hash_map:
                return [hash_map[complement], i]
            hash_map[a] = i
