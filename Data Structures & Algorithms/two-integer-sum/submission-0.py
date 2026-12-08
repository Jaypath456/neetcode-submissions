class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mpp = {}

        for i, num in enumerate(nums):
            tar = target - num
            if tar in mpp:
                return [mpp[tar],i]
            else:
                mpp[num]=i
        