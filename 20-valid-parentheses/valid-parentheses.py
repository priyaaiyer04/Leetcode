class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        l=[]
        for i in s:
        
            if len(l)>0 and (i==')' or i=='}' or i==']') :
                
                    if l[-1]=='(' and i==')':
                        
                        l.pop()
                    elif l[-1]=='[' and i==']':
                        
                        l.pop()
                    elif l[-1]=='{' and i=='}':
                    
                        l.pop()
                    else:
                        l.append(i)
            else:
                l.append(i)
           
        if len(l)==0:
            return True
        return False