class Solution(object):
    def removeDuplicates(self, s):
        """
        :type s: str
        :rtype: str
        """
        st=[]
        for i in s:
            if len(st)==0:
                st.append(i)
            elif len(st)>0 and i!=st[-1]:
                st.append(i)
            
            else:
                while len(st)>0 and st[-1]==i:
                    
                    st.pop()
        s1=""
        while len(st)!=0:
            c=st.pop()
            s1=c+s1
        return s1