class Solution(object):
    def twoSum(self, numbers, target):
        start=0
        length=len(numbers)
        end=length-1
        while end>start:
            if numbers[start]+numbers[end]==target:
                return [start+1,end+1]
            elif numbers[start]+numbers[end]>target:
                end-=1
            else:
                start+=1
        return -1
            
        """
        :type numbers: List[int]
        :type target: int
        :rtype: List[int]
        """
        