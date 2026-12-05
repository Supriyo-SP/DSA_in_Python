#1071. Greatest Common Divisor of Strings
class Solution(object):
    def gcdOfStrings(self, str1, str2):
        """
        :type str1: str
        :type str2: str
        :rtype: str
        """
        if str1 + str2 != str2 + str1:
            return ""
        def gcd(x,y):
            while y != 0:
                x,y = y, x % y
            return x
        max_length = gcd(len(str1), len(str2))
        return str1[:max_length]
