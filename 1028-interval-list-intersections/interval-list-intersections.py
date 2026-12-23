class Solution(object):
    def intervalIntersection(self, firstList, secondList):
        """
        :type firstList: List[List[int]]
        :type secondList: List[List[int]]
        :rtype: List[List[int]]
        """
        ans=[]
        i=0
        j=0
        while i<len(firstList) and j<len(secondList):
            if (firstList[i][1]>=secondList[j][0] and firstList[i][0]<=secondList[j][0]) or (secondList[j][1]>=firstList[i][0] and firstList[i][0]>=secondList[j][0]):
                print(firstList[i][1],secondList[j][0])
                ans.append([max(secondList[j][0],firstList[i][0]),min(firstList[i][1],secondList[j][1])])
            if firstList[i][1]<=secondList[j][1]:
                i+=1
            else:
                j+=1
        return ans