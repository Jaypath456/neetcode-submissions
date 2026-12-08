class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mpp = {}

        for i in nums:
            if i in mpp:
                mpp[i] += 1
            else:
                mpp[i] = 1

        res = sorted(mpp, key=mpp.get, reverse=True)
        return res[:k]