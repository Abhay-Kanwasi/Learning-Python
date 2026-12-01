"""
53. Maximum Subarray
Given an integer array nums, find the subarray with the largest sum, and return its sum.

Example 1:
Input: nums = [-2,1,-3,4,-1,2,1,-5,4]
Output: 6
Explanation: The subarray [4,-1,2,1] has the largest sum 6.

Example 2:
Input: nums = [1]
Output: 1
Explanation: The subarray [1] has the largest sum 1.

Example 3:
Input: nums = [5,4,-1,7,8]
Output: 23
Explanation: The subarray [5,4,-1,7,8] has the largest sum 23.


Constraints:
1 <= nums.length <= 105
-104 <= nums[i] <= 104
 

Follow up: If you have figured out the O(n) solution, try coding another solution using the divide and conquer approach, which is more subtle.
"""

def maxSubArray(nums: list[int]) -> int:
    current_sum = max_sum = nums[0]
    
    for num in nums[1:]:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)
    
    return max_sum

# Time Complexity: O(n)
# Space Complexity: O(1)


def maxSubArray(nums: list[int]) -> int:
    def helper(l, r):
        if l == r:
            return nums[l]
        mid = (l + r) // 2

        # Best crossing the midpoint (must include mid and mid+1)
        left_sum = float('-inf')
        cur = 0
        for i in range(mid, l - 1, -1):
            cur += nums[i]
            left_sum = max(left_sum, cur)

        right_sum = float('-inf')
        cur = 0
        for i in range(mid + 1, r + 1):
            cur += nums[i]
            right_sum = max(right_sum, cur)

        cross = left_sum + right_sum
        return max(helper(l, mid), helper(mid + 1, r), cross)

    return helper(0, len(nums) - 1)


def maxSubArray(nums: list[int]) -> int:
        min_prefix = 0
        prefix = 0
        best = float('-inf')
        for num in nums:
            prefix += num
            best = max(best, prefix - min_prefix)
            min_prefix = min(min_prefix, prefix)
        return best