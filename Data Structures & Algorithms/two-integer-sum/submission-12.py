class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        count = {}

        for i in range(len(nums)):
            if nums[i] in count.keys():
                return [count.get(nums[i]), i]
            
            count[target - nums[i]] = i

        return []