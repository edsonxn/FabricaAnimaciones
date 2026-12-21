"""Pose por correspondencias (solvePnP) con f barrido y punto principal fijo; devuelve la pose en el formato de blender_poses."""
import sys, json, math, numpy as np, cv2
d = json.load(open(sys.argv[1]))           # {"pp":[934,540], "pares":[[[x,y,z],[u,v],peso],...], "objetivo_y": 3262.5}
pp = d["pp"]; P3 = np.array([p[0] for p in d["pares"]], float); P2 = np.array([p[1] for p in d["pares"]], float)
mejor = None
for f in np.arange(*d.get("f", [500, 4000]), 5):
    K = np.array([[f, 0, pp[0]], [0, f, pp[1]], [0, 0, 1]], float)
    ok, rv, tv = cv2.solvePnP(P3, P2, K, None, flags=cv2.SOLVEPNP_SQPNP if len(P3) >= 3 else 0)
    if not ok: continue
    ok, rv, tv = cv2.solvePnP(P3, P2, K, None, rv, tv, True, cv2.SOLVEPNP_ITERATIVE)
    pr, _ = cv2.projectPoints(P3, rv, tv, K, None)
    e = np.sqrt(((pr.reshape(-1, 2) - P2) ** 2).sum(1))
    if mejor is None or e.mean() < mejor[0]:
        mejor = (e.mean(), f, rv, tv, e)
em, f, rv, tv, e = mejor
R = cv2.Rodrigues(rv)[0]; C = (-R.T @ tv).ravel()
fwd = R.T @ np.array([0, 0, 1.0]); up = R.T @ np.array([0, -1.0, 0])
# OpenCV: x derecha, y abajo, z adelante; el mundo glTF tiene y arriba
pitch = math.degrees(math.asin(-fwd[1])); yaw = math.degrees(math.atan2(fwd[0], -fwd[2]))
roll = math.degrees(math.atan2(np.dot(np.cross(fwd, [0, 1, 0]), up), up[1]))
H = 1080; vfov = math.degrees(2 * math.atan(H / 2 / f))
ty = d.get("objetivo_y", C[1] - 10)
t = (ty - C[1]) / fwd[1]                    # punto del rayo central a la altura del objetivo
T = C + fwd * t
print("err px", np.round(e, 1), "medio %.1f" % em, "f %.0f vfov %.2f roll %.2f" % (f, vfov, roll))
print("C", np.round(C, 2), "yaw %.2f pitch %.2f" % (yaw, pitch))
pose = [float(T[0]), float(T[2]), float(T[1]), float(t), yaw, pitch, vfov, pp[0]]
print("POSE", json.dumps([round(v, 3) for v in pose]))
json.dump(dict(pose=pose, err=[float(v) for v in e], err_medio=float(em), f=float(f), roll=roll, C=C.tolist()),
          open(sys.argv[2], "w"), indent=1)
