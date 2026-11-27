# Pair condition C (first-order Robin Hood step with Z fixed):
#   C(X,Y; c) = (log X - log Y) . [ 2c (X - Y) - psi(X) + psi(Y) ],  psi(X)_i = X_i (log X_i + H(X)),
# with c = min(H(X), H(Y)).  Test for random pairs and for comonotone (same-order) pairs.
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1])); n = int(sys.argv[2]); N = int(sys.argv[3]); mode = sys.argv[4]
H = lambda P: -(P*np.log(P)).sum()
psi = lambda P: P*(np.log(P) + H(P))
def C(X, Y, c): return (np.log(X) - np.log(Y)) @ (2*c*(X - Y) - psi(X) + psi(Y))
worst = (np.inf, None)
for t in range(N):
    X = rng.dirichlet(np.ones(n)*rng.choice([0.2, 1, 5])); Y = rng.dirichlet(np.ones(n)*rng.choice([0.2, 1, 5]))
    X = np.maximum(X, 1e-12); Y = np.maximum(Y, 1e-12); X /= X.sum(); Y /= Y.sum()
    if mode == 'como': X = np.sort(X)[::-1]; Y = np.sort(Y)[::-1]
    c = min(H(X), H(Y)); v = C(X, Y, c)
    nrm = ((np.log(X)-np.log(Y))**2 @ (X+Y))
    if v/nrm < worst[0]: worst = (v/nrm, X, Y)
print(n, mode, 'min C/norm', worst[0]); print(' X', np.round(worst[1], 5)); print(' Y', np.round(worst[2], 5))
