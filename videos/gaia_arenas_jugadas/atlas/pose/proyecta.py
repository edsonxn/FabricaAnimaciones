# -*- coding: utf-8 -*-
"""Proyector en CPU del GLB de la arena para resolver la pose de la cámara del juego (Gavilán, 20-dic-2026).
Sin GPU: triángulos con color medio de su textura, pintados de atrás hacia delante (cv2). Coordenadas = glTF del GLB
(x este, y arriba, z sur). Cámara: posición C, yaw (grados, 0 = mira a -z, + gira hacia +x), pitch (grados, + mira abajo),
f en px, punto principal (cx, cy); sin roll (la cámara de WoW no rola).

  python proyecta.py cenital <glb> <salida.png> --centro x,z --lado 300 [--px 2048]
  (como módulo) Escena(glb, centro, radio).render(C, yaw, pitch, f, W, H, pp) -> imagen BGR
"""
import math
import sys

import cv2
import numpy as np
import trimesh


def _color_mat(mat, cache):
    k = id(mat)
    if k in cache:
        return cache[k]
    col = np.array([150, 150, 150], float)
    try:
        img = getattr(mat, "baseColorTexture", None) or getattr(mat, "image", None)
        if img is not None:
            a = np.asarray(img.convert("RGB").resize((16, 16)), float).reshape(-1, 3)
            col = a.mean(0)
        f = getattr(mat, "baseColorFactor", None)
        if f is not None:
            col = col * (np.array(f[:3], float) / (255.0 if max(f[:3]) > 1 else 1.0))
    except Exception:
        pass
    nombre = (getattr(mat, "name", "") or "").lower()
    if "slime" in nombre:
        col = np.array([60, 230, 40], float)
    cache[k] = col
    return col


class Escena:
    def __init__(self, glb, centro, radio=220.0, ymin=None):
        sc = trimesh.load(glb, force="scene")
        V, Fc, C, N, ORG = [], [], [], [], []
        cache = {}
        base = 0
        self.nombres = []
        for nodo in sc.graph.nodes_geometry:
            T, gname = sc.graph[nodo]
            g = sc.geometry[gname]
            if not hasattr(g, "faces") or len(g.faces) == 0:
                continue
            v = trimesh.transformations.transform_points(g.vertices, T)
            tri = v[g.faces]
            cen = tri.mean(1)
            m = (np.abs(cen[:, 0] - centro[0]) < radio) & (np.abs(cen[:, 2] - centro[1]) < radio)
            if not m.any():
                continue
            mat = getattr(g.visual, "material", None)
            col = _color_mat(mat, cache) if mat is not None else np.array([150, 150, 150], float)
            V.append(tri[m])
            C.append(np.repeat(col[None], m.sum(), 0))
            ORG.append(np.full(m.sum(), gname, dtype=object))
            self.nombres.append((nodo, int(m.sum())))
        self.T = np.concatenate(V)            # (n, 3, 3)
        self.col = np.concatenate(C)
        self.org = np.concatenate(ORG)
        e1 = self.T[:, 1] - self.T[:, 0]
        e2 = self.T[:, 2] - self.T[:, 0]
        n = np.cross(e1, e2)
        self.N = n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-9)
        luz = np.array([.35, .85, .4]); luz /= np.linalg.norm(luz)
        sh = .45 + .55 * np.abs(self.N @ luz)
        self.rgb = np.clip(self.col * sh[:, None], 0, 255)

    @staticmethod
    def rot(yaw, pitch):
        """R mundo→cámara (OpenCV: x der, y abajo, z adelante)."""
        y, p = math.radians(yaw), math.radians(pitch)
        fwd = np.array([math.sin(y) * math.cos(p), -math.sin(p), -math.cos(y) * math.cos(p)])
        der = np.array([math.cos(y), 0.0, math.sin(y)])
        aba = np.cross(fwd, der)
        return np.stack([der, aba, fwd])

    def proyecta(self, P, C, yaw, pitch, f, pp):
        R = self.rot(yaw, pitch)
        q = (np.asarray(P, float) - C) @ R.T
        z = q[..., 2]
        u = pp[0] + f * q[..., 0] / np.maximum(z, 1e-3)
        v = pp[1] + f * q[..., 1] / np.maximum(z, 1e-3)
        return np.stack([u, v], -1), z

    def render(self, C, yaw, pitch, f, W, H, pp=None, fondo=(40, 40, 40)):
        pp = pp or (W / 2, H / 2)
        C = np.asarray(C, float)
        uv, z = self.proyecta(self.T, C, yaw, pitch, f, pp)
        ok = (z > .5).all(1)
        ok &= ((uv[..., 0] > -W) & (uv[..., 0] < 2 * W) & (uv[..., 1] > -H) & (uv[..., 1] < 2 * H)).all(1)
        idx = np.where(ok)[0]
        orden = idx[np.argsort(-z[idx].mean(1))]
        img = np.full((H, W, 3), fondo, np.uint8)
        pts = np.round(uv * 4).astype(np.int32)
        for i in orden:
            r, g, b = self.rgb[i]
            cv2.fillConvexPoly(img, pts[i], (int(b), int(g), int(r)), lineType=cv2.LINE_AA, shift=2)
        return img

    def cenital(self, centro, lado, px):
        img = np.full((px, px, 3), (40, 40, 40), np.uint8)
        x0, z0 = centro[0] - lado / 2, centro[1] - lado / 2
        s = px / lado
        uv = np.stack([(self.T[..., 0] - x0) * s, (self.T[..., 2] - z0) * s], -1)
        orden = np.argsort(self.T[..., 1].max(1))
        pts = np.round(uv * 4).astype(np.int32)
        for i in orden:
            r, g, b = self.rgb[i]
            cv2.fillConvexPoly(img, pts[i], (int(b), int(g), int(r)), lineType=cv2.LINE_AA, shift=2)
        paso = 10
        for k in range(int(x0 // paso) * paso, int(x0 + lado) + paso, paso):
            X = int((k - x0) * s)
            cv2.line(img, (X, 0), (X, px), (0, 200, 255) if k % 50 == 0 else (90, 90, 90), 1)
            if k % 50 == 0:
                cv2.putText(img, str(k), (X + 3, 18), cv2.FONT_HERSHEY_SIMPLEX, .55, (0, 220, 255), 2)
        for k in range(int(z0 // paso) * paso, int(z0 + lado) + paso, paso):
            Y = int((k - z0) * s)
            cv2.line(img, (0, Y), (px, Y), (0, 200, 255) if k % 50 == 0 else (90, 90, 90), 1)
            if k % 50 == 0:
                cv2.putText(img, str(k), (3, Y - 4), cv2.FONT_HERSHEY_SIMPLEX, .55, (0, 220, 255), 2)
        return img

    def altura(self, x, z):
        """y más alta de los triángulos que cubren (x, z) (para poner los puntos en el piso/tope)."""
        T = self.T
        m = (np.abs(T[..., 0].mean(1) - x) < 3) & (np.abs(T[..., 2].mean(1) - z) < 3)
        return float(T[m][..., 1].max()) if m.any() else None


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "cenital":
        glb, sal = a[1], a[2]
        op = dict(zip(a[3::2], a[4::2]))
        cen = [float(v) for v in op["--centro"].split(",")]
        lado = float(op.get("--lado", 300)); px = int(op.get("--px", 2048))
        E = Escena(glb, cen, radio=lado / 2 + 20)
        print("triángulos", len(E.T))
        cv2.imwrite(sal, E.cenital(cen, lado, px))
        print("ok", sal)
