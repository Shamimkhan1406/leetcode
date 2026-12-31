class Solution(object):
    def maximumSum(self, arr):
        keep = arr[0]
        skip = 0
        res = arr[0]
        for i in range(1,len(arr)):
            num = arr[i]
            skip = max(keep,skip+num)
            keep = max(num,keep+num)
            res = max(res,keep,skip)
        return res
        """
        :type arr: List[int]
        :rtype: int
        """
        