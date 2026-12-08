class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mpp={}

        for word in strs:
            key = ''.join(sorted(word))

            if key in mpp:
                mpp[key].append(word)
            else:
                 mpp[key] = [word]
        
        return list(mpp.values())
