class Solution(object):
    def canAliceWin(self, n):
        """
        :type n: int
        :rtype: bool
        """
        i = 10
        while n >= 0:
            if n - i >= 0:
                n = n-i
                if n - (i-1) < 0:
                    return True
                else:
                    n = n - (i-1)
            else:
                return False
            i-=2
        