class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        if len(hamsters) == hamsters.count("H"):
            return - 1

        if len(hamsters) < 3:
            return hamsters.count("H")

        if hamsters[0] == hamsters[1] == "H" or hamsters[-1] == hamsters[-2] == "H":
            return -1

        for i in range(1, len(hamsters) - 1):
            if hamsters[i] == hamsters[i-1] == hamsters[i+1] == "H":
                return -1
        res = 0
        i = 0
        while i < len(hamsters):
            if hamsters[i] == "H":
                if i+1 < len(hamsters) and hamsters[i+1] == "H":
                    res += 2
                    i += 4
                else:
                    res += 1
                    i += 3
            else:
                i += 1
        return res