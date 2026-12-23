import cv2, numpy as np, sys
M = {"foles": (.50, .44, .55), "clement": (.665, .368, .31), "burton": (.48, .21, .38), "jeffery": (.62, .135, .21),
     "kelce": (.50, .30, .62), "roberts": (.45, .14, .40), "white": (.45, .16, .36), "graham": (.44, .175, .30),
     "pederson": (.44, .30, .50), "reich": (.48, .30, .75)}
minis = []
for k, (fx, fy, fs) in M.items():
    im = cv2.imread(f"_orig_{k}.jpg"); H, W = im.shape[:2]
    s = int(fs * W); x0 = int(np.clip(fx * W - s / 2, 0, W - s)); y0 = int(np.clip(fy * H - s / 2, 0, H - s))
    c = cv2.resize(im[y0:y0 + s, x0:x0 + s], (512, 512), interpolation=cv2.INTER_LANCZOS4)
    if k == "clement":      # cara en sombra: se aclara (21-dic)
        l = cv2.cvtColor(c, cv2.COLOR_BGR2LAB).astype(np.float32); L = l[..., 0] / 255; l[..., 0] = np.clip(L ** .55 * (1 - .12 * L), 0, 1) * 255
        l[..., 1:] = 128 + (l[..., 1:] - 128) * 1.12; c = cv2.cvtColor(np.clip(l, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
    cv2.imwrite(f"{k}.jpg", c, [cv2.IMWRITE_JPEG_QUALITY, 92])
    m = cv2.resize(c, (200, 200)); cv2.putText(m, k, (4, 194), 0, .55, (0, 255, 255), 1); minis.append(m)
while len(minis) % 5: minis.append(np.zeros_like(minis[0]))
cv2.imwrite(sys.argv[1], np.vstack([np.hstack(minis[i:i + 5]) for i in range(0, len(minis), 5)]))
