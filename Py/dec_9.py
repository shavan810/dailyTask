# question is two list any one , add both give reult with sorted as well as duplicate 

class Solution:
    def mergeTwoLists(self, list1, list2):
        result = list1 + list2
        sortedVal=result.sort()
        return sortedVal
	    
obj=Solution()
print(obj.mergeTwoLists([1, 2, 4], [1, 3, 4]))	