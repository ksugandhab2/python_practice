class Solution(object):
    def guessNumber(self, n):
        """
        :type n: int
        :rtype: int
        """
        left = 1
        right  = n
        while left <= right:
            mid = left + (right - left)//2
            pick_status = guess(mid)
            if pick_status == 0:
                return mid
            elif pick_status == -1:
                right = mid - 1
            else:
                left = mid + 1
        return left