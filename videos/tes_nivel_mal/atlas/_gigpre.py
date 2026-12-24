import gig_pose, importlib
nm = [n.get("name", "") for n in N]; REST_ = {}
for n in N:
    if "skin" in n:
        sk = j["skins"][n["skin"]]
        for a, m in zip(sk["joints"], acc(sk["inverseBindMatrices"]).reshape(-1, 4, 4).transpose(0, 2, 1)): REST_.setdefault(a, np.linalg.inv(m))
CB = np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1]], float); CI = np.linalg.inv(CB)
_s = open("mazo_gigante.py", encoding="utf8").read(); exec(_s[_s.index("def lado(n)"):_s.index("def J(n)")])
def Jp(cond): a = next(a for a in REST_ if cond(nm[a])); return CB[:3, :3] @ REST_[a][:3, 3]
hb = {q: Jp(lambda n: "UpperArm" in n and lado(n) == q) for q in "RL"}; cd = {q: Jp(lambda n: "Forearm" in n and "Twist" not in n and lado(n) == q) for q in "RL"}; mn = {q: Jp(lambda n: "Hand" in n and lado(n) == q) for q in "RL"}
PO = gig_pose.Pose(hb, cd, mn, Jp(lambda n: "Spine1" in n), Jp(lambda n: "Spine2" in n), Jp(lambda n: "Neck" in n), 1 if Jp(lambda n: "Toe0" in n)[1] > Jp(lambda n: "Foot" in n)[1] else -1, {q: 1 if mn[q][0] > 0 else -1 for q in "RL"})
_v = pose
def pose(t):
    G = PO(t / 2.6); g0 = _v(0); D = {}
    def g(a): return CI @ G[grupo(nm[a])] @ CB @ REST_[a] if a in REST_ else g0(a)
    return g
