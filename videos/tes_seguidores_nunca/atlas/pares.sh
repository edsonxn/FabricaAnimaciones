#!/bin/bash
# pares.sh at_a at_b : dos hojas grandes lado a lado -> rev/_par.jpg
for n in $1 $2; do python hojag.py $n; cp rev/_z.jpg rev/_z_$n.jpg; done
python - $1 $2 <<'P'
import sys
from PIL import Image
A,B=[Image.open(f'rev/_z_{q}.jpg') for q in sys.argv[1:3]]; W=Image.new('RGB',(A.width+B.width,max(A.height,B.height))); W.paste(A,(0,0)); W.paste(B,(A.width,0)); W.save(f'rev/_par_{sys.argv[1]}.jpg',quality=88)
P
