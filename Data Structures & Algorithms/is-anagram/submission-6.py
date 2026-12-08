class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        mpp = {}
        if len(s) != len(t):
            return False
        for i in s:
            if i in mpp:
                mpp[i] +=1
            else:
                mpp[i] = 1
                
        for i in t:
            if i in mpp:
                mpp[i] -= 1
                if mpp[i] < 0:
                    return False
            else:
                return False
        
        # for key, value in mpp.items():
        #     if value != 0:
        #         return False

        return True