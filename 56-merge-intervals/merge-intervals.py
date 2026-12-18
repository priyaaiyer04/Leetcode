class Solution(object):
    def merge(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: List[List[int]]
        """
        intervals.sort()
        l1=[]
        start1=intervals[0][0]
        end1=intervals[0][1]
        for i in range(len(intervals)-1):
            
            start2=intervals[i+1][0]
            end2=intervals[i+1][1]
            
            if end1>=start2:
                if len(l1)>0:
                    l1.pop()
                l1.append([start1,max(end1,end2)])
                start1=start1
                end1=max(end1,end2)
            else:
                if [start1,end1] not in l1:
                    l1.append([start1,end1])
                start1=intervals[i+1][0]
                end1=intervals[i+1][1]
                l1.append([start1,end1])
            print(start1,end1,start2,end2)   
        if len(intervals)==1:
            return intervals
        return l1