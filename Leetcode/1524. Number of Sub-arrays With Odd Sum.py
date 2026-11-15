class Solution(object):
    def numOfSubarrays(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        MOD = 10**9 + 7
        even = 1
        count,odd,prefix = 0,0,0
        for num in arr:
            prefix += num
            if prefix % 2 == 0:
                count += odd
                even += 1
            else:
                count += even
                odd += 1
        return count % MOD
        # n = len(arr)
        # for i in range(n):
        #     for j in range(i,n):
        #         if sum(arr[i:j+1]) % 2 != 0:
        #             count+=1
        # return count            