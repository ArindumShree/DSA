class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        ans=0
        s=s[::-1]
        s=s.strip()
        for i in s:
            if i.isalnum():
                ans+=1
            else:
                break
        return ans