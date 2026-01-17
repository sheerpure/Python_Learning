class Solution:
    def isPalindrome(self, x: int) -> bool:
        # 1. 負數直接不可能是回文
        if x < 0:
            return False
            
        # 2. 轉換成字串
        s = str(x)
        n = len(s)
        
        # 3. 跑 n/2 次迴圈即可 (你的邏輯)
        for i in range(n // 2):
            # 比對第 i 位與對應的倒數第 i 位
            if s[i] != s[n - 1 - i]:
                # 如果有一對不相等，直接判定失敗
                return False
        
        # 4. 全部比對完都沒失敗，就是回文
        return True