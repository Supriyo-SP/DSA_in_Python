class Solution(object):
    def digitSum(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """
        while len(s) > k:
            res = ""
            for i in range(0, len(s), k):
                chunk = s[i:i+k]
                digit_sum = sum(int(digit) for digit in chunk) 
                res += str(digit_sum)
            s = res
        return s