class Solver:
    def makeDir(self, f):
        r = f.read().splitlines()
        d = {}
        for line in r:
            n = r.count(line)
            ldir = d.setdefault(n, [])
            if line not in ldir:
                ldir.append(line)
        return d
    def getProduct(self, d, NProduct : int, GetMaxElseMin : bool):
        l = list(d)
        product = 1
        count = 0
        while count < NProduct:
            n = max(l) if GetMaxElseMin else min(l)
            target = d[n]
            length = len(target)
            count += length
            for i in range(length):
                product *= int(target[i])
            l.remove(n)
        return product
    def Solve(self, f) -> int:
        d = self.makeDir(f)
        product = self.getProduct(d, 3, False)
        return product