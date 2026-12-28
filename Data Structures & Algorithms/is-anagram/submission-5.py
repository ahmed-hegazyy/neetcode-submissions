class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        count1=Counter(s)
        count2=Counter(t)

        for i in count1:
           if count1[i] != count2[i]:
                return False
        return True
        
          # Time Complixity : O(n)
         
