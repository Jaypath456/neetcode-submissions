class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        mpp = set()
        for i in nums:
            mpp.add(i)

        if len(mpp) != len(nums):
            return True
        else:
            return False
            

        