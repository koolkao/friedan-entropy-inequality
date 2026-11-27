# Friedan's generalized entropy inequality: the original paper proof

This is the first, informal write-up of the proof (26 November 2026), kept for reference. The formalized
route, which differs in places, is described in [`NOTE.md`](../NOTE.md). Parts I and II (the reductions from general
n to n = 2) were developed in this project with AI assistance (Claude). The n = 2 argument (Part III) adapts a sketch proposed by Gemini 4 Neon;
gaps found in a referee pass on that sketch are repaired here, with a simpler parametrization. Three
separate model referees (Astra 6.2, Fable, Gemini 4 Neon) judged this write-up correct. Numerical checks of every
lemma are in `numerics/` (see the end). AI assistance is disclosed in the README; the author is responsible for the
content.

## Statement

Let n >= 1, let X, Y be probability vectors on {1..n}, and let 0 <= a <= 1. Put
z_i = X_i^a Y_i^(1-a), K = sum_i z_i, and, when K > 0, Z = z/K. With H(P) = -sum P_i log P_i
(0 log 0 = 0):

**Theorem.** a H(X) + (1-a) H(Y) >= K^2 H(Z).

Write eta(t) = -t log t (eta(0) = 0) and D(X,Y) = a H(X) + (1-a) H(Y) - K^2 H(Z).

## Part 0. Reductions

- Conventions: real powers with 0^0 = 1 (as in the Lean statement of PR #1491). If K = 0 (disjoint
  supports, 0 < a < 1) the right side is read as 0 and D = a H(X) + (1-a) H(Y) >= 0. (Lean's
  statement assumes K > 0.)
- If a in {0,1}, then Z = Y or Z = X and K = 1, so D = 0. (Under the other convention, z_i = 0 when
  an entry is 0, a = 1 gives K = X(supp Y) and Z = X conditioned on supp Y; then by grouping
  H(X) >= K H(Z) >= K^2 H(Z).)
- From now on 0 < a < 1. On the set {K > 0}, D is continuous in (X,Y), because t -> t^a and
  t -> t^(1-a) are continuous on [0,1] and H is continuous on the simplex. Strictly positive pairs
  are dense there: (1-e)X + e u and (1-e)Y + e u, with u uniform, keep K > 0 for small e. So it is
  enough to prove D >= 0 when every X_i and every Y_i is > 0.
- (Hoelder) K <= 1, with equality iff X = Y. If X = Y then D = 0. So also assume X != Y, hence
  0 < K < 1.

## Part I. Reduction to at most three atoms (fixed K)

Fix positive (X,Y) with 0 < K < 1. For each i put
  Z_i = z_i / K,  p_i = X_i / Z_i,  q_i = Y_i / Z_i,
so that p_i^a q_i^(1-a) = z_i / Z_i = K.

**Lemma 1 (atom form).** D(X,Y) = sum_i [ c_i eta(Z_i) - e_i Z_i ], where
  c_i = a p_i + (1-a) q_i - K^2,   e_i = a p_i log p_i + (1-a) q_i log q_i,
and c_i >= K - K^2 >= 0.

*Proof.* K^2 H(Z) = -K sum z_i log(z_i/K) = sum_i K z_i log(K/z_i), so
D = sum_i T_i with T_i = a eta(X_i) + (1-a) eta(Y_i) - K z_i log(K/z_i). Substitute X_i = p_i Z_i,
Y_i = q_i Z_i and z_i = K Z_i. Then eta(p Z) = p eta(Z) - Z p log p, and similarly for q, and
K z log(K/z) = K^2 Z log(1/Z) = K^2 eta(Z). This gives the stated form. By weighted AM-GM,
a p_i + (1-a) q_i >= p_i^a q_i^(1-a) = K >= K^2. QED

**Proposition A.** There is a pair (X',Y') of probability vectors supported on at most 3 indices,
with every entry on the support > 0, such that K(X',Y') = K and D(X',Y') <= D(X,Y).

*Proof.* Let P = { W in R^n : W >= 0, sum W_i = 1, sum W_i p_i = 1, sum W_i q_i = 1 }.
P is a nonempty (it contains Z) compact polytope. For W in P define X'_i = W_i p_i and
Y'_i = W_i q_i. These are probability vectors, and z'_i = W_i p_i^a q_i^(1-a) = K W_i, so
K' = K and Z' = W. Lemma 1 applied to (X',Y'), with the same p_i, q_i on the indices where
W_i > 0 (and zero contribution where W_i = 0, since eta(0) = 0), gives
D(X',Y') = F(W) := sum_i [ c_i eta(W_i) - e_i W_i ].
F is concave on P (c_i >= 0, eta concave) and continuous. P is the convex hull of its finitely many
extreme points, so writing Z as a convex combination of extreme points V_k,
F(Z) >= sum lambda_k F(V_k) >= min_k F(V_k). An extreme point of {W >= 0 : M W = b} with M of size
3 x n has linearly independent support columns, hence at most 3 nonzero entries. Take (X',Y') from
the minimizing extreme point. Its nonzero entries are W_i p_i > 0 and W_i q_i > 0. A one-atom
extreme point would need p_i = q_i = 1, hence K = 1, which is excluded; so (X',Y') has 2 or 3 atoms,
X' != Y' and 0 < K' = K < 1. With 2 atoms go directly to Part III. QED

## Part II. From three atoms to two (fixed ratios, K varies)

Let (X,Y) be positive on {1,2,3} (Part I; drop the zero atoms) with X != Y.

*Merging.* If two indices have the same ratio r_i = X_i/Y_i, they have the same (p_i,q_i).
Merging them (adding their W's) keeps K and the linear part of F and replaces
c eta(W_i) + c eta(W_j) by c eta(W_i + W_j), which is no larger (eta is subadditive). So we may
assume the three ratios are distinct, or else we are already at two atoms (then go to Part III). (All three equal would
force r_i = 1, X = Y.)

*The fiber.* With r = (r_1, r_2, r_3) fixed and distinct, let
  S = { w in R^3 : w >= 0, w_1 + w_2 + w_3 = 1, r_1 w_1 + r_2 w_2 + r_3 w_3 = 1 }.
For w in S the pair (r w, w) is a pair of probability vectors with ratios r, and (X,Y) = (rY, Y)
with Y in S. Since (1,1,1) and r are not parallel, S is a segment, and Y lies in its relative interior
(all Y_i > 0): the kernel of the two constraints is one-dimensional, spanned by some d, and
Y +- s d stays in S for small s. Each endpoint has at least one zero coordinate, so it is a pair supported on at most
two indices. Put f(w) = D(r w, w). On the relative interior of S all three w_i are > 0 and the
ratios are distinct, so X != Y and 0 < K < 1 there; on all of S, K > 0.

**Lemma 2 (second derivative along the fiber).** Let w be in the relative interior of S (all
w_i > 0), let d != 0 with sum d = 0 and sum r d = 0, and put t_i = d_i / w_i. Write E_X, E_Y,
E_Z for expectations under X = r w, Y = w and Z = z/K, and put m = E_Z[t]. Then
  -(d^2/ds^2) f(w + s d) at s = 0  equals
  Q(t) = a E_X[t^2] + (1-a) E_Y[t^2] - K^2 E_Z[t^2] + K^2 m^2 - 2 K^2 m E_Z[t log Z],
and the constraints read E_X[t] = E_Y[t] = 0.

*Proof.* Let rho_i = r_i^a, so z_i = rho_i w_i and K = sum rho_i w_i is linear in w. Using
K^2 H(Z) = K sum_i eta(rho_i w_i) + K^2 log K (this holds because sum rho_i w_i = K), we get
f(w) = a sum eta(r_i w_i) + (1-a) sum eta(w_i) - K N - K^2 log K with N = sum eta(rho_i w_i).
Along w + s d: K' = k := sum rho_i d_i, K'' = 0, N' = -sum rho_i d_i (log(rho_i w_i) + 1),
N'' = -sum rho_i d_i^2 / w_i, (K^2 log K)'' = k^2 (2 log K + 3),
(sum eta(r_i w_i))'' = -sum r_i d_i^2 / w_i, (sum eta(w_i))'' = -sum d_i^2 / w_i. Hence
-f'' = sum (a r_i + 1 - a) d_i^2/w_i + 2 k N' + K N'' + k^2 (2 log K + 3)
     = sum c_i d_i^2 / w_i - 2 k sum rho_i d_i log Z_i + k^2,
with c_i = a r_i + 1 - a - K rho_i (not the c_i of Lemma 1), after writing log(rho_i w_i) = log Z_i + log K and collecting
the k^2 terms (-2k^2 log K - 2k^2 + 2k^2 log K + 3k^2 = k^2). Now substitute d_i = t_i w_i:
r_i w_i = X_i, w_i = Y_i, rho_i w_i = K Z_i, so sum c_i d_i^2/w_i = a E_X t^2 + (1-a) E_Y t^2
- K^2 E_Z t^2, k = K m, and sum rho_i d_i log Z_i = K E_Z[t log Z]. The constraints become
sum Y_i t_i = 0 and sum X_i t_i = 0. QED

(Numerical check: this formula agrees with a 50-digit finite-difference second derivative to
relative error 6e-18 on 200 random cases, `numerics/checkQ.py`.)

**Lemma 3 (lower bound).** Under the hypotheses of Lemma 2,
  Q(t) >= (K m^2 / (1-K)) * [ 1 + 2K(1-K) H(Z) - K^2 V(Z) ],
where V(Z) = Var_Z(log Z) = sum Z_i (log Z_i)^2 - H(Z)^2 is the varentropy.

*Proof.*
1. Let g_i = a r_i + 1 - a - rho_i. By weighted AM-GM (a r_i + (1-a)*1 >= r_i^a), g_i >= 0, and
   sum g_i w_i = a + (1-a) - K = 1 - K. Since c_i = g_i + (1-K) rho_i,
   sum c_i w_i t_i^2 = sum g_i w_i t_i^2 + K(1-K) E_Z[t^2].
2. With E_Z[t^2] = Var_Z(t) + m^2 and E_Z[t log Z] = Cov_Z(t, log Z) - m H(Z):
   Q = sum g_i w_i t_i^2 + K(1-K) Var_Z(t) + K m^2 + 2K^2 m^2 H(Z) - 2K^2 m Cov_Z(t, log Z).
3. Using E_Y t = E_X t = 0: K m = sum rho_i w_i t_i - a sum r_i w_i t_i - (1-a) sum w_i t_i
   = -sum g_i w_i t_i. By Cauchy-Schwarz with weights g_i w_i >= 0,
   K^2 m^2 <= (sum g_i w_i)(sum g_i w_i t_i^2) = (1-K) sum g_i w_i t_i^2.
4. |Cov_Z(t, log Z)| <= sqrt(Var_Z(t) V(Z)), and 2xy <= x^2 + y^2 with
   x = sqrt(K(1-K) Var_Z t), y = K^2 |m| sqrt(V) / sqrt(K(1-K)) gives
   2K^2 |m| |Cov| <= K(1-K) Var_Z(t) + K^3 m^2 V(Z) / (1-K).
5. Combining: Q >= K^2 m^2/(1-K) + K m^2 + 2K^2 m^2 H(Z) - K^3 m^2 V(Z)/(1-K)
   = (K m^2/(1-K)) [K + (1-K) + 2K(1-K) H(Z) - K^2 V(Z)]. QED

**Lemma 4 (varentropy on three points).** For every probability vector P on 3 points, V(P) < 1.
(Numerically, max V = 0.76180... at (0.0617, 0.0617, 0.8767).)

*Proof.* V is continuous on the closed simplex (t log^2 t -> 0), so it has a maximizer.
- Boundary maximizer: then P is one-point (V = 0) or two-point, (W, 1-W) with 0 < W < 1, logit
  L = log(W/(1-W)), and
  V = W(1-W) L^2 = L^2 / (4 cosh^2(L/2)). Since 2 cosh(L/2) >= 2 + L^2/4 > |L|, V < 1.
- Interior maximizer: with u_i = log P_i, dV/dP_i = u_i^2 + 2u_i + 2H(u_i + 1)
  = u_i^2 + 2(1+H) u_i + 2H. Lagrange conditions make this the same for all i, so the u_i are roots
  of one quadratic and P takes at most two distinct values. If one value, P is uniform and V = 0.
  Otherwise P has the value A on k indices and B on 3-k indices (k = 1 or 2). With W = kA and
  L = log(W/(1-W)), V = W(1-W) (log(A/B))^2 and log(A/B) = L + log 2 (k = 1) or L - log 2 (k = 2).
  So V <= (|L| + log 2)^2 / (4 cosh^2(L/2)). Finally 2 cosh(L/2) >= 2 + L^2/4 > |L| + log 2, because
  L^2/4 - |L| + 2 - log 2 = (|L|/2 - 1)^2 + 1 - log 2 > 0. So V < 1. QED

**Proposition B.** If (X,Y) is positive on three points and X != Y, then either D(X,Y) >= 0 or
there is a pair (X'',Y'') positive on two points with D(X'',Y'') <= D(X,Y). (Equal ratios: merge, which
already gives two atoms; all three equal: X = Y. Otherwise use S as below. A minimizing one-atom
endpoint gives D(X,Y) >= 0 directly.)

*Proof.* After merging, the ratios are distinct. By Lemmas 2, 3 and 4, at every relative interior
point of S and in every admissible direction, -f'' = Q >= (K m^2/(1-K)) (1 - V(Z)) >= 0, using
K <= 1, H >= 0, V >= 0 (so K^2 V <= V) and V(Z) < 1 (Z lives on 3 points). If m = 0 the
bound gives Q >= 0 directly. So f is concave on the relative interior of S
and, being continuous on S, concave on S. Hence f(Y) >= min(f at the two endpoints), and each
endpoint is a pair supported on at most two indices with positive entries there (K > 0 at the
endpoints because some coordinate of w is positive; a one-atom endpoint has X = Y and D = 0). QED

**Corollary.** The Theorem for all n follows from the Theorem for n = 2 (positive entries).

## Part III. The case n = 2

Parametrize positive two-point vectors by logits: X = (e^{A/2}, e^{-A/2}) / (2 cosh(A/2)), and
Y likewise with logit B. (In Part III, t denotes a logit and Q(u) a path function; they are unrelated to t and Q of
Part II.) Let l(t) = log(2 cosh(t/2)) and let h(t) = l(t) - t l'(t) be the binary
entropy of the two-point law with logit t (l'(t) = tanh(t/2)/2, l''(t) = (1/4) sech^2(t/2) =
p(1-p) > 0 where p = e^{t/2}/(2cosh(t/2))). Then h is even, h'(t) = -t l''(t), so h decreases on
[0, inf). With w = a A + (1-a) B,
  z = (e^{w/2}, e^{-w/2}) / [ (2cosh(A/2))^a (2cosh(B/2))^(1-a) ],
  K = 2 cosh(w/2) / [ (2cosh(A/2))^a (2cosh(B/2))^(1-a) ],  H(Z) = h(w).

**Symmetries.** D is unchanged by (A,B) -> (-A,-B) (relabel the points) and by
(A,B,a) -> (B,A,1-a) (swap X and Y). Note z_i = X_i^a Y_i^(1-a) is invariant under the second.

**Lemma 5.** d(p) = -p^2 log p + (1-p)^2 log(1-p) >= 0 for p in [1/2, 1).

*Proof.* d(1/2) = 0 and d(p) -> 0 as p -> 1. d'(p) = 2 H_2(p) - 1, where H_2 is binary entropy;
H_2 decreases from log 2 to 0 on [1/2,1), so d' changes sign at most once, from + to -. So the minimum of d
on [1/2,1) is approached at an end, and d >= min(d(1/2), d(1^-)) = 0. QED

**Step 1 (opposite signs reduce to equal signs).** Let Omega(t) = 4 cosh^2(t/2) h(t)
= h/(p(1-p)). Then K^2 H(Z) = Omega(w) / [ (2cosh(A/2))^{2a} (2cosh(B/2))^{2(1-a)} ].
Omega is even, and on t >= 0 (p in [1/2,1)) d Omega/dp = d(p)/(p(1-p))^2 >= 0 by Lemma 5, since
the numerator of the derivative of h_2(p)/(p(1-p)) is p(1-p) log((1-p)/p) + (2p-1) H_2(p) = d(p).
So Omega(t) is nondecreasing in |t|. Suppose A >= 0 >= B (else apply (A,B) -> (-A,-B)). Replacing B
by -B leaves a H(X) + (1-a) H(Y) and the denominator unchanged (h and cosh are even), and changes
w = aA - (1-a)|B| into aA + (1-a)|B|, whose absolute value is at least as large. So K^2 H(Z) does
not decrease, and D(A,B) >= D(A,-B). It is therefore enough to treat A, B >= 0, and by the second
symmetry A >= B >= 0.

**Step 2 (equal signs: a monotone path).** Let A >= B >= 0, delta = A - B >= 0, w = aA + (1-a)B.
For u in [0,1] put A(u) = w + (1-a) u delta and B(u) = w - a u delta, so A(0) = B(0) = w,
A(1) = A, B(1) = B, and A(u) >= w >= B(u) >= B >= 0. Then a A(u) + (1-a) B(u) = w for all u, so the
pair with logits (A(u), B(u)) has the same Z (logit w) and
  K(u) = 2 cosh(w/2) / [ (2cosh(A(u)/2))^a (2cosh(B(u)/2))^(1-a) ],  K(0) = 1, K(1) = K.
Let L(u) = a h(A(u)) + (1-a) h(B(u)) and Q(u) = L(u)/K(u)^2. Then Q(0) = h(w) = H(Z) and
Q(1) = (a H(X) + (1-a) H(Y))/K^2, so the Theorem for this pair is Q(1) >= Q(0). Differentiating,
  L' = a(1-a) delta [h'(A(u)) - h'(B(u))],
  (log K)' = -a(1-a) delta [l'(A(u)) - l'(B(u))],
  Q' = K^{-2} (L' - 2 L (log K)') = K^{-2} a(1-a) delta [ h'(A) - h'(B) + 2 L (l'(A) - l'(B)) ]
(arguments at u). Since A >= B >= 0: h(B) >= h(A), so L >= h(A) >= 0, and l'(A) - l'(B) >= 0.
So the bracket is >= Delta(A,B) := h'(A) - h'(B) + 2 h(A) (l'(A) - l'(B)).

**Lemma 6.** Delta(A,B) >= 0 for A >= B >= 0.

*Proof.* l''' = -l'' tanh(t/2), so h'' = -l'' - t l''' = -l''(t) (1 - t tanh(t/2)), and
d Delta/dB = -h''(B) - 2 h(A) l''(B) = l''(B) [ 1 - B tanh(B/2) - 2 h(A) ].
The bracket strictly decreases in B >= 0, so dDelta/dB changes sign at most once, from + to -;
hence the minimum of Delta(A, .) on [0, A] is min(Delta(A,0), Delta(A,A)). Delta(A,A) = 0. With p = e^{A/2}/(2cosh(A/2)) in
[1/2,1): A = log(p/(1-p)), l''(A) = p(1-p), tanh(A/2) = 2p - 1, h(A) = H_2(p), and
Delta(A,0) = -A l''(A) + h(A) tanh(A/2) = -p(1-p) log(p/(1-p)) + (2p-1) H_2(p) = d(p) >= 0
(Lemma 5). QED

So Q' >= 0 on [0,1] (Q is smooth there), Q(1) >= Q(0), and the case n = 2 holds. With Parts 0-II
this proves the Theorem. QED

## What was checked numerically (all in `numerics/`)

- `red3.py`: Proposition A on 3000 random configurations (n = 4..7): the minimum of D over the
  vertices of P never exceeds D (the 3 apparent exceptions had all vertices skipped as
  ill-conditioned).
- `checkQ.py`: Lemma 2 formula vs. 50-digit finite differences (relative error 6e-18); the Lemma 3
  bound (Q minus bound >= 0 in all 200 cases); max varentropy on 3 points = 0.7618 (on 4 points it
  is 1.023, so Lemma 4 really needs n = 3, which Part I supplies).
- `hess.py`, `fib3.py`, `fiber2c.py`: fiber concavity for n = 3..6 (generalized eigenvalue
  Q/A >= 0.12 in all searches).
- `part3.py`: Delta >= 0 on a grid, d >= 0, Omega monotone, and the flip identity (40 digits).
- `n2claims.py`: the flip inequality (200000 samples) and monotonicity of Q(u) (20000 paths).
- `n2.py` and earlier random searches: no counterexample to the full inequality.
