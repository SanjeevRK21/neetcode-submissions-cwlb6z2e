class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""

        countt, counts= {},{}

        for c in t:
            countt[c] = 1 + countt.get(c, 0)

        l, have, need = 0, 0, len(countt)
        res, reslen = [-1,-1],float('infinity') 

        for i in range(len(s)):
            c = s[i]
            counts[c] = 1 +  counts.get(c, 0)

            if c in countt and counts[c] == countt[c]:
                have += 1

            while have == need:
                if(i-l+1)< reslen:
                    res = [l,i]
                    reslen = i-l+1

                counts[s[l]] -= 1
                if s[l] in countt and counts[s[l]] < countt[s[l]]:
                    have -= 1

                l += 1

        l, r = res

        return s[l:r+1] if reslen != float("infinity") else ""









        




        