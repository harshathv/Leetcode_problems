class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        temp=[]
        for char in nums:
            left=0
            right=len(temp)
            while left<right:
                mid=(left+right)//2
                if temp[mid]<char:
                    left=mid+1
                else:
                    right=mid
            if len(temp)==left:
                temp.append(char)
            else:
                temp[left]=char
        return len(temp)
                
        