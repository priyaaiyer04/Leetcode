class Solution(object):
    def insert(self, intervals, newInterval):
        """
        :type intervals: List[List[int]]
        :type newInterval: List[int]
        :rtype: List[List[int]]
        """
        
        intervals.append(newInterval)
           
        print(intervals)
        ans=[]
        intervals.sort()
        start1=intervals[0][0]
        end1=intervals[0][1]
        for i in range(len(intervals)-1):
            
                start2=intervals[i+1][0]
                end2=intervals[i+1][1]
                if end1>=start2:
                    if [start1,max(start1,start2)] not in ans:
                        
                        start1=start1
                        end1=max(end1,end2)
                else:
                    ans.append([start1,end1])
                    start1=start2
                    end1=end2
        ans.append([start1,end1])
        return ans