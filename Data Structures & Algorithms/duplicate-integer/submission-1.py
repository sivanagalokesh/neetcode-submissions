class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        result = False
        lst = []

        for i in nums:
            if i not in lst:
                lst.append(i)
            else:
                result = True
                break
        return result