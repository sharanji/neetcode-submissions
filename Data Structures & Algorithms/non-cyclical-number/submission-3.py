class Solution:
    def square_digits(self, n: int) -> list:
        
        _sum = 0
        while n > 0:
            digit = n % 10
            n = n // 10
            _sum += (digit * digit)

        return _sum

    def isHappy(self, n: int, seen: set = None) -> bool:

        slow, fast = n, self.square_digits(n)

        while slow != fast:
            fast = self.square_digits(fast)
            fast = self.square_digits(fast)
            slow = self.square_digits(slow)
        
        return fast == 1