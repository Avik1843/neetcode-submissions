class Solution:
    def search(self, nums: List[int], target: int) -> int:
        st,end=0,len(nums)
        while st<end:
            mid=(end+st)//2
            if nums[mid]==target:
                return mid
            elif nums[mid]<target:
                st+=1
            else:
                end-=1
        return -1
                    