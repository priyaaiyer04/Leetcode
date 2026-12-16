class NumArray(object):

    def __init__(self, nums):
        """
        :type nums: List[int]
        """
        self.nums=nums
        self.pre=[]
        a=0
        
        for i in self.nums:
            a+=i
            self.pre.append(a)
    def sumRange(self, left, right):
        """
        :type left: int
        :type right: int
        :rtype: int
        """
        
    
        if left<=right and left>0:
            return self.pre[right]-self.pre[left-1]
        if left==0:
            return self.pre[right]
        return None

# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)