import heapq

class G:
    def __init__(s):
        s.v = {}
        s.e = {}
    def al(s, x):
        if x not in s.v:
            s.v[x] = {}
            s.e[x] = {}
    def rl(s, x):
        if x in s.v:
            del s.v[x]
            del s.e[x]
            for k in list(s.e.keys()):
                s.e[k].pop(x, None)
    def ar(s, a, b, w):
        if a in s.v and b in s.v:
            s.e[a][b] = w
    def rr(s, a, b):
        if a in s.e and b in s.e[a]:
            del s.e[a][b]
    def sp(s, st, en):
        d = {v: float('inf') for v in s.v}
        d[st] = 0
        q = [(0, st)]
        while q:
            dist, u = heapq.heappop(q)
            if u == en:
                return dist
            if dist != d[u]:
                continue
            for nb, w in s.e[u].items():
                nd = dist + w
                if nd < d[nb]:
                    d[nb] = nd
                    heapq.heappush(q, (nd, nb))
        return -1
    def rch(s, st):
        v = {st}
        q = [st]
        while q:
            u = q.pop(0)
            for nb in s.e[u]:
                if nb not in v:
                    v.add(nb)
                    q.append(nb)
        return list(v)

g = G()
for x in ["Hosp","Sch","Store","Park","Lib","Cafe","Gym"]:
    g.al(x)

g.ar("Hosp","Sch",5)
g.ar("Hosp","Store",3)
g.ar("Sch","Store",2)
g.ar("Store","Park",4)
g.ar("Park","Lib",1)
g.ar("Lib","Cafe",3)
g.ar("Cafe","Gym",2)
g.ar("Gym","Hosp",6)
g.ar("Sch","Park",3)
g.ar("Store","Lib",5)
g.ar("Park","Gym",1)
g.ar("Cafe","Hosp",4)

print("shortest path hosp -> store:", g.sp("Hosp","Store"))
print("reachable from hosp:", g.rch("Hosp"))
