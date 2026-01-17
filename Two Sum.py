class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        # 第一層迴圈
        for i in range(n):
            # 第二層迴圈：從 i 的下一位開始
            for j in range(i + 1, n):
                # 判斷相加是否等於 target
                if nums[i] + nums[j] == target:
                    return [i, j]
        return []