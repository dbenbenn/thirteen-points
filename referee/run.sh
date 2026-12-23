cd /tmp/ref13; gcc -O3 -march=native -ffast-math -o m m.c -lm
python3 - <<'P'
import numpy as np
rs=np.unique(np.concatenate([np.geomspace(1e-4,.02,12),np.arange(.02,.4,.005),[129/512,507/256,1035/512,2+1e-6,2.0005],np.arange(.4,1.95,.01),np.arange(1.95,2.06,.001),np.arange(2.06,12,.01),np.arange(12,48.01,.04)]))
J=[(r,900 if 1.9<r<2.1 else int(min(1200,max(200,100*r)))) for r in rs]
for k in range(4): open(f'in{k}','w').writelines('%.10g %d\n'%j for j in J[k::4])
P
./m 300 > torus & for k in 0 1 2; do ./m < in$k > out$k & done; wait; ./m <in3 >out3; cat out? > t.txt; wc -l t.txt; cat torus
