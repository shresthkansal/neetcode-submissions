from collections import deque

class Solution:
    def isPalindrome(self, s: str) -> bool:
        stack = deque()
        s = s.split(' ')
        a = ''.join(s)
        for i in a:
            if i.isalpha() == True or i.isdigit() == True:
                stack.append(i.lower())
            
        return list(stack)==list(stack)[::-1]
    