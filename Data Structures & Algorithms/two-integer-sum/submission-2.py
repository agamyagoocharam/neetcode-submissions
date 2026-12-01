class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dct = {}
        for i, v in enumerate(nums):
            diff = target - v
            if diff in dct:
                return [dct[diff], i]
            dct[v] = i
        return []