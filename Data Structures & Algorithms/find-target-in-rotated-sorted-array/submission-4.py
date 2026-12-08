class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        n = len(nums)
        r = n-1

        while l<r:
            m = (l+r)//2

            if nums[m]>nums[r]:
                l = m+1
            else:
                r = m
        
        # return nums[l]
        min_i = l

        if min_i == 0:
            l ,r = 0 , n-1
        elif target <= nums[min_i-1] and target >= nums[0]:
            r = min_i -1
            l = 0
        else:
            l = min_i
            r = n-1
        
        while l<=r:
            m = (l+r)//2
            
            if nums[m] == target:
                return m
            elif target < nums[m]:
                r = m - 1
            elif target > nums[m]:
                l = m + 1
            # else:
        return -1
