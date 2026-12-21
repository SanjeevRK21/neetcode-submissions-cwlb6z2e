class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        ape = 0
        jammu = {}
        farmmost = 0

        maxyboi = 0

        for remu in range(len(s)):
            jammu[s[remu]] = 1 + jammu.get(s[remu], 0)

            maxyboi = max(maxyboi, jammu[s[remu]])

            while remu - farmmost + 1 - maxyboi > k:
                jammu[s[farmmost]] -= 1
                farmmost += 1

            ape = max(ape, remu - farmmost + 1)

        return ape

        