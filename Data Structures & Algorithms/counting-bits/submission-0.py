class Solution:
    def countBits(self, n: int) -> List[int]:

        ans = []
        def count1(n):
            count = 0

            while n:

                count += n&1

                n >>=1

            return count

        for i in range(n+1):
            ans.append(count1(i))

        return ans


        