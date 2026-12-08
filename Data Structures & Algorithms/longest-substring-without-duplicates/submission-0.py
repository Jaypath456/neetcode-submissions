class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)

        seen=set()
        ans=0

        r,l=0,0

        while r < n:
            # print(s[r])
            while seen and s[r] in seen:
                seen.remove(s[l])
                l+=1
            seen.add(s[r])
            ans=max(ans,r-l+1)
            r+=1
        return ans