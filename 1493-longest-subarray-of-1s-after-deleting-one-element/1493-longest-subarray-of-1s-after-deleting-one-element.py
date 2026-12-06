class Solution:
    def longestSubarray(self, nums: list[int]) -> int:

        start = 0
        max_length = 0
        zero = 0

        for end in range(len(nums)):

            if(nums[end] == 0):

                zero += 1

            while(zero > 1):

                if(nums[start] == 0):

                    zero -= 1

                start += 1

            max_length = max(max_length, end - start)

        return max_length
        