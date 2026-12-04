class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        
        count0=students.count(0)
        count1=len(students)-count0

        for sandwiche in sandwiches:
            if sandwiche == 0:
                if count0 == 0:
                    return count1
                count0 -=1
            else:
                if count1 == 0:
                    return count0
                count1 -=1

        return 0


