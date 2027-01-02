class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        
        L=0
        R=len(numbers)-1
        while L<R:
          if numbers[L] + numbers[R] == target :
            return [L+1,R+1]
          elif numbers[L] + numbers[R] > target :
            R -= 1 
          else:
            L += 1
        return []
          
          # Time Complexity: O(n)
