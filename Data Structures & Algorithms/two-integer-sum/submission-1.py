class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        result = []
        i = 0
        while i < len(nums) - 1:
            Target = target - nums[i]
            for j in range(i + 1, len(nums)):
                if nums[j] == Target:
                    result.append(i)
                    result.append(j)
                    break
            i += 1
        return result
                


            
        