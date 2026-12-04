class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        numOfStudents=len(students)
        count=Counter(students)

        for sandwiche in sandwiches:
            if count[sandwiche] > 0:
                count[sandwiche]-=1
                numOfStudents-=1
            else:
              return numOfStudents
        
        return numOfStudents
        

        


