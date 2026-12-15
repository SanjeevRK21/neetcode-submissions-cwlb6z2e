class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        rep = defaultdict(list)

        for s in strs:
            sor = "".join(sorted(s))
            rep[sor].append(s)

        return list(rep.values())