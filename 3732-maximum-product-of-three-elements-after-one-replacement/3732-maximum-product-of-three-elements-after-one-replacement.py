class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        # if(len(nums)<=3):
        #     val = min(nums)

        #     pos = 0
        #     neg = 0

        #     for i in range(len(nums)):
        #         if(nums[i]<0):
        #             neg += 1
        #         else:
        #             pos += 1

        #     if(pos>neg):
        #         for i in range(len(nums)):
        #             if(nums[i]==val):
        #                 nums[i]=10**5
        #     else:
        #         for i in range(len(nums)):
        #             if(nums[i]==val):
        #                 nums[i]=-10**5

        #     ans = 1

        #     for i in range(len(nums)):
        #         ans*=nums[i]
        #     return ans
        # else:
        #     nums.sort()

        #     main = []
        #     for i in range(3):
        #         if(nums[i]<0):
        #             main.append(nums[i])

        #     val = min(main)

        #     pos = 0
        #     neg = 0

        #     for i in range(len(main)):
        #         if(main[i]<0):
        #             neg += 1
        #         else:
        #             pos += 1

        #     if(pos>neg):
        #         for i in range(len(main)):
        #             if(main[i]==val):
        #                 main[i]=10**5
        #     else:
        #         for i in range(len(main)):
        #             if(main[i]==val):
        #                 main[i]=-10**5

        #     ans = 1

        #     for i in range(len(main)):
        #         ans*=main[i]
        #     return ans

        nums.sort()

        a = 0
        b = 0

        for x in nums:
            x = abs(x)

            if x >= a:
                b = a
                a = x
            elif x > b:
                b = x

        ans = a * b * (10**5)

        if len(nums) >= 4:
            x = nums[-1] * nums[-2] * nums[-3]
            y = nums[0] * nums[1] * nums[-1]

            ans = max(ans, x, y)

        return ans