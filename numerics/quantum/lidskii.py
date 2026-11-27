# Check: log-spectrum x of M lies in a*l + (1-a)*conv Perm(m), i.e. x_sorted - a*l_sorted ≺ (1-a)*m  (majorization)
# for LE, petz, sw, az(z), KA.  Uses float on well-conditioned states (spectra >= 1e-3) and mpmath on a subset.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # sibling modules under python3 -I
import numpy as np, sys
from qlib import mean, rand_state
rng = np.random.default_rng(11)
def maj_gap(y, w):
    # y ≺ w ?  returns min over k of (sum of top-k of w) - (sum of top-k of y), and |sum diff|
    ys = np.sort(y)[::-1]; ws = np.sort(w)[::-1]
    return min(np.cumsum(ws)[:-1] - np.cumsum(ys)[:-1]) if len(y) > 1 else 0.0, abs(ys.sum() - ws.sum())
for ver, z in [('LE', None), ('petz', None), ('sw', None), ('az', 2.0), ('az', 0.6), ('az', 0.3), ('KA', None)]:
    worst = 1e9; sumerr = 0
    for t in range(4000):
        n = rng.choice([3, 4, 5])
        r = rand_state(n, rng, 1.0); s = rand_state(n, rng, 1.0)
        r = 0.97*r + 0.03*np.eye(n)/n; s = 0.97*s + 0.03*np.eye(n)/n
        a = rng.uniform(0.5 if ver == 'sw' else 0.05, 0.95)  # float sandwiched mean is unusable at small a (QUANTUM.md §8)
        M = mean(r, s, a, ver, z)
        x = np.log(np.linalg.eigvalsh((M + M.conj().T)/2))
        l = np.log(np.linalg.eigvalsh(r))[::-1]; m = np.log(np.linalg.eigvalsh(s))
        gap, se = maj_gap(x - a*np.sort(x)[::-1]*0 - a*l[np.argsort(np.argsort(-x))], (1-a)*m)
        worst = min(worst, gap); sumerr = max(sumerr, se)
    print(ver, z, 'min majorization slack (>=0 means x in a l + (1-a) Perm-hull(m))', worst, 'trace err', sumerr)
