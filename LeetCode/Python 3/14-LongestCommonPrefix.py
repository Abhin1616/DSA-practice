class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        substr=""
        short=min(strs, key=len)
        n = len(strs)
        for i in range(len(short)):
            m=0
            for word in strs:
                if short[i]==word[i]:
                    m+=1
                else:
                    return substr
            if m==n: 
                substr+=short[i]
        return substr