# gemini (455 s)

### Referee Report: `friedan-entropy-inequality` v1.0.0 → v1.1.0

I verified the proof in `QUANTUM.md` §§1–5, the side-remark algebra in §6, the literature/citation checks against `LITERATURE.md`, the cross-file labelling, and the embedded scripts/outputs purely by hand.

**Summary of mathematical verification (no blockers found):**
- **§1 (setup & sandwiched $a \to 0^+$ limit):** The Hamiltonian-to-density-matrix identification ($\rho = \rho_{H_1}$, $\sigma = \rho_{H_0}$, $a = \alpha$) and log-base invariance are exact. The sandwiching argument $m^a \sigma^{1-a} \le M_a \le L^a \sigma^{1-a}$ via congruence and operator monotonicity of $t \mapsto t^a$ holds for faithful $\rho$ in the $\sigma \cdots \rho \cdots \sigma$ ordering (which is the ordering in the table), giving $M_a \to \sigma$.
- **§3 Step 1 (weak log-majorization (W)):** All three arguments (LE via Ky Fan 1949 Thm 1; $\alpha$-$z$ via $RT^2R = (RT)(RT)^*$ and Horn 1950 / MOA 9.H.1; KA via Löwner–Heinz, symmetry $\sigma \#_a \rho = \rho \#_{1-a} \sigma$, tensor powers, and restriction to $\Lambda^k \mathbb{C}^n$, or Ando–Hiai Cor. 2.3 with $p = 1$) have the right directions, orderings, and hypotheses for faithful $\rho, \sigma$, with determinant equality at $k = n$.
- **§3 Steps 2–3 (monotonicity and Schur-convexity of $g$):** Recomputed by hand: $\partial_i g = K \mu_i [H(Z) - \log Z_i] \ge 0$ (strict for $n \ge 2$); $\partial_i g - \partial_j g = (\mu_i - \mu_j) K B$ with $B = H(Z) - \frac{1}{2}\log(Z_i Z_j) - t \coth t$; for two atoms ($1/2 < y < 1$), $2(2y-1) B_2(y) = 4[-y^2 \log y + (1-y)^2 \log(1-y)] = 4 d(y) \ge 0$ by Lemma C; for more atoms, subadditivity of $\eta$ on $[0, \infty)$ gives $B \ge B_2(y) + \Delta$ with $\Delta \ge (1-w)(1 - H_2(y)) \ge 0$ using natural log ($-\log w \ge 1-w$, $H_2 \le \log 2 < 1$). Schur–Ostrowski (MOA 3.A.4 on $\mathbb{R}^n$) applies cleanly.
- **§3 Step 4 (from (W) to Proposition A and Theorem 2):** The two-line proof of MOA 3.A.8 via $v = (y_1, \dots, y_{n-1}, y_n - \delta)$ is valid ($v$ stays sorted, $x \prec v$, $v \le y$). Comparing $g(\log \mu)$ to $g(\log c)$ properly keeps each side's own trace, and Theorem 1 applies at the aligned pair $(p, q)$. The zero-eigenvalue perturbation $\mu^\varepsilon = (\mu_1, \dots, \mu_r, \varepsilon, \dots, \varepsilon)$ with $0 < \varepsilon \le \min(\mu_r, c_n)$ preserves sorting and (W) for all $k$, and continuity of $\tilde{g}$ on $[0,\infty)^n \setminus \{0\}$ closes Proposition A.
- **§4 (Corollary B):** Positive $1$-homogeneity holds for all five means; continuity for Petz/$\alpha$-$z$/sandwiched on $0 < a < 1$, monotone decreasing convergence for KA, the KA range bound $\operatorname{ran}(\sigma \#_a \rho) \subseteq \operatorname{supp}\rho \cap \operatorname{supp}\sigma$ for $0 < a < 1$, the Duhamel bound $\|e^{A_\varepsilon + E_\varepsilon} - e^{A_\varepsilon}\| \le \|E_\varepsilon\| e^{\|E_\varepsilon\|} \to 0$ (using $A_\varepsilon \le 0$ for $0 < \varepsilon \le 1$ and $\lambda_{\max}(A_\varepsilon + E_\varepsilon) \le \|E_\varepsilon\|$), and continuity of $\tilde{g}$ extended by $\tilde{g}(0) = 0$ via $0 \le \tilde{g}(\mu) \le K^2 \log n$ all check out—except for the missing $0 < a < 1$ hypothesis in the LE bullet (Finding 1 below).
- **§5–§6 & §8 (Remarks and side findings):** All asymptotics in Remark 2 (including signs and the `gen_beta.txt` values $1.99701, 1.99590, 1.98495$), the general-$a$ Rényi coefficient $8a(1-a)(2\log 2 - \gamma)$, the closed-form Rényi-2 counterexample $4e^2\log 2 - \log(1+4e^2) < 0$, the $n$-point threshold $2\log n$, the Tsallis $\gamma = 10$ counterexample (checked to match first-order expansion around $a = 1$ and both `side_remarks.txt` and `renyi_tsallis_10_2.txt`), and the Tsallis $2 < \gamma < 3$ coefficient $4T_0 - \gamma 2^{2-\gamma}$ and $\gamma = 2$ degeneracy ($D \equiv 0$) were independently recomputed and match the embedded outputs.
- **Paper-proof labelling & AI disclosure:** Unmistakable across `README.md`, `QUANTUM.md`, `NOTE.md`, `CHANGELOG.md`, `CITATION.cff`, and `.zenodo.json`. The "Lean formalization is in progress separately" wording makes no promises or timelines. Credits and AI-assistance/non-human-review disclosures are clear.
- **Citations:** Theorem/lemma/corollary/equation numbers, pages, and DOIs match `LITERATURE.md` (with one minor precision nit on Audenaert–Datta eq. (28) and one metadata mismatch between `CITATION.cff` and `.zenodo.json`).

---

### Findings

#### 1. [Should-fix] `QUANTUM.md`, §4 (Proof of Corollary B, **LE** bullet) — Missing $0 < a < 1$ restriction makes the range claim false at $a \in \{0, 1\}$
- **Problem:** Unlike the first bullet ("Petz, $\alpha$-$z$ ($z > 0$) and sandwiched, $0 < a < 1$"), the **LE** bullet does not restrict to $0 < a < 1$, yet applies Hiai–Petz (1993) Lemma 4.1 and concludes that the $\varepsilon I$-regularized LE mean converges to $\exp(a \log \rho \mathbin{\dot{+}} (1-a)\log \sigma)$ with range $\operatorname{supp}\rho \cap \operatorname{supp}\sigma$. At $a \in \{0, 1\}$ this is false whenever $\operatorname{supp}\rho \ne \operatorname{supp}\sigma$ (e.g., at $a = 1$, $M(\rho + \varepsilon I, \sigma + \varepsilon I) = \rho + \varepsilon I \to \rho$, whose range is $\operatorname{supp}\rho$, not $\operatorname{supp}\rho \cap \operatorname{supp}\sigma$; Hiai–Petz Lemma 4.1 requires both weights to be strictly positive). Additionally, the Duhamel estimate $\|e^{(1-s)A_\varepsilon}\| \le 1$ relies specifically on the operator (spectral) norm, which is left implicit.
- **Fix:** Change `**LE.**` to `**LE, 0 < a < 1.**` (endpoints are already handled by the next bullet), and state "(operator norm)" at the first appearance of $\|\cdot\|$ in that bullet.

#### 2. [Should-fix] `QUANTUM.md`, §2 (Corollary B statement) — Range restriction for sandwiched mean comes too late
- **Problem:** Corollary B opens with *"Let $\rho$ and $\sigma$ be arbitrary density matrices and fix $a$. Define each mean by regularization, $M(\rho, \sigma) := \lim_{\varepsilon \to 0^+} M(\rho + \varepsilon I, \sigma + \varepsilon I)$. The limit exists, as §4 shows. ... For $a \in \{0, 1\}$, it equals $\sigma$ or $\rho$."* The restriction `(sandwiched: 0 < a ≤ 1)` appears only in the next sentence. Read literally, the earlier sentences assert that the regularized sandwiched mean exists at $a = 0$ and equals $\sigma$, contradicting the table and §4 ("except sandwiched, which is excluded at $a = 0$").
- **Fix:** Put the range restriction in the opening sentence: *"Let $\rho$ and $\sigma$ be arbitrary density matrices and fix $a$ in the range of the table (sandwiched: $0 < a \le 1$)."* Also write *"For $a = 0$ or $a = 1$, it equals $\sigma$ or $\rho$, respectively."* (In §4's **Endpoints** bullet, add *"and $0 \cdot \log \sigma_\varepsilon = 0$"* alongside the zeroth-power parenthetical so the LE formula is covered explicitly too.)

#### 3. [Should-fix] `README.md`, "Theorem 2" (`**Proof idea.**`, item 2) and "Literature and novelty — Theorem 2 (quantum)" — Unhedged novelty wording
- **Problem:** Two places in `README.md` drop the novelty hedge used everywhere else (`QUANTUM.md` §2, `CITATION.cff`, `.zenodo.json`):
  1. Under `**Proof idea.**` (diff line 125): `2. The new lemma: g(x) = (Σ e^{x_i})² H(softmax x) is increasing and Schur-convex on ℝⁿ.`
  2. Under `### Theorem 2 (quantum)` (diff line 188): `- The ingredients of step 1 of the proof idea are classical. What is new is the Schur-convexity lemma and the reduction to the classical theorem.` (Hedged only six lines later.)
- **Fix:**
  1. Change to `2. The key lemma (new as far as we found): g(x) = ...`
  2. Change to `- The ingredients of step 1 of the proof idea are classical. What is new, as far as we searched, is the Schur-convexity lemma and the reduction to the classical theorem.`

#### 4. [Should-fix] `QUANTUM.md`, §6 (Side findings, item 1, third sub-bullet) — Numerical non-violation treated as lower bound on the threshold
- **Problem:** *"The exact threshold in $(1.2, 2 \log 2]$ is open."* Writing $(1.2, 2 \log 2]$ presupposes that the Rényi inequality holds at $\gamma = 1.2$, whereas the preceding bullet only reports that float Nelder–Mead search found no violation at $n = 2$ (and §8 notes $n = 3$).
- **Fix:** Change to *"The exact threshold in $[1, 2 \log 2]$ is open (numerical searches found no violation at $\gamma = 1.2$ for $n = 2, 3$)."*

#### 5. [Nit] `QUANTUM.md`, §5 (Remark 4, Classical byproduct) — Unstated positivity for $\log X, \log(Y \circ \pi)$
- **Problem:** The displayed majorization $a \log X + (1-a) \log(Y \circ \pi) \prec a \log X^\downarrow + (1-a) \log Y^\downarrow$ involves $-\infty$ if $X$ or $Y$ has zero entries.
- **Fix:** Qualify *"For positive probability vectors $X, Y$ and every permutation $\pi$,"* and note that the $K^2 H(Z)$ extremality extends to general probability vectors by continuity (with $K^2 H(Z) = 0$ when $K = 0$).

#### 6. [Nit] `QUANTUM.md`, §1 (text below the table) — Precision of Audenaert–Datta eq. (28) citation
- **Problem:** *"As $z \to \infty$ the $\alpha$-$z$ mean tends to LE (Audenaert–Datta §4, eq. (28), for equal supports)."* As `LITERATURE.md` notes, eq. (28) gives the limit of the relative entropy $\frac{1}{\alpha-1}\log \operatorname{Tr}(\cdots)$ rather than the matrix limit itself (though both follow from Lie–Trotter).
- **Fix:** Change to *"...tends to LE by Lie–Trotter (see Audenaert–Datta §4, eq. (28) for the divergence, for equal supports)."*

#### 7. [Nit] `QUANTUM.md`, §7 (Sources searched) & `README.md` (Literature and novelty — Theorem 2) — Minor search/limitation omissions
- **Problem:**
  1. `QUANTUM.md` §7 lists *"The full texts of Daniel Friedan's papers since 2017."* Since MO 138395 is from 2013, the 2017 cutoff looks arbitrary without the context from `LITERATURE.md` (all 25 arXiv papers checked; the 9 after 2017 full-text grepped).
  2. `README.md`'s Theorem 2 limitations omit two Theorem-2-specific caveats from `QUANTUM.md` §7: title-only screening of OpenAlex citers and web-only physics phrasings.
- **Fix:** In `QUANTUM.md` §7, write *"Daniel Friedan's arXiv papers (titles and abstracts, plus full texts after 2017)."* In `README.md`, add *"In addition, OpenAlex citers were screened by title, physics phrasings were tried in web search only, and a matching lemma could exist under another name (see `QUANTUM.md` §7)."*

#### 8. [Nit] `CITATION.cff` and `.zenodo.json` — Reference list mismatch and sandwiched domain
- **Problem:**
  1. `.zenodo.json` adds four DOIs (`Ando–Hiai`, `Hiai–Petz`, `Audenaert–Datta`, `MOA`), while `CITATION.cff` adds only `Ando–Hiai` and `Audenaert–Datta`.
  2. Both abstracts state Theorem 2 for five means without writing `0 <= a <= 1` in the Theorem 2 sentence or noting `(0 < a <= 1)` for the sandwiched mean (unlike `README.md` and `QUANTUM.md`).
- **Fix:** Add `Hiai–Petz` (1993) and `Marshall–Olkin–Arnold` (2011) to `CITATION.cff` `references`, and write `for 0 <= a <= 1` and `sandwiched (0 < a <= 1)` in both abstracts.

#### 9. [Nit] `numerics/quantum/chain.py` (lines 8, 29) and `QUANTUM.md` §8 (`lidskii.py` row) — Script/table polish
- **Problem:**
  1. In `chain.py` line 8, `mp.mpf('0.4')` is created at import time under mpmath's default `dps = 15`, producing `0.4000000000000000222...` in `chain_1_120.txt` (mathematically harmless since it is still a valid $z > 0$, just noisy).
  2. Line 29's comment says `# ... and det equality`, which `range(1, n)` does not check (intentionally, since $k = n$ has zero slack).
  3. In `QUANTUM.md` §8, the `lidskii.py` row writes `x↓ − a l↓ ≺ (1 − a) m` without defining `x, l, m`.
- **Fix:** In `QUANTUM.md` §8, gloss `x = log spec M, l = log spec ρ, m = log spec σ`. In `chain.py`, remove `, and det equality` from the comment (and optionally pass `'0.4'` as a string converted after setting `mp.mp.dps` if regenerating `chain_1_120.txt`).

#### 10. [Nit / Release checklist] Unverifiable references in this diff
- `QUANTUM.md`, `README.md`, and `CHANGELOG.md` cite `reviews/v1.1/` and `REVIEW-RESPONSES.md`; ensure both are committed before tagging `v1.1.0`.
- `QUANTUM.md` names the Lean lemma for Lemma C as `Friedan.dd_nonneg`; since `FriedanEntropy/Proof.lean` was not embedded, confirm that exact declaration name exists in `v1.0.0`.
- *(Optional bonus, no change required)*: In `QUANTUM.md` §6 item 3, the sign of $4T_0 - \gamma 2^{2-\gamma}$ on all of $(2, 3)$ actually admits a two-line proof if desired: it equals $\frac{2^{2-\gamma}}{\gamma-1} h(\gamma)$ with $h(\gamma) = 2^\gamma - (\gamma^2 - \gamma + 2)$, where $h(1) = h(2) = h(3) = 0$ and $h'''(\gamma) = (\log 2)^3 2^\gamma > 0$, so by Rolle's theorem $h$ has no other zeros and is strictly negative on $(2, 3)$. Leaving it as an honest grid observation is also completely fine.

---

### Overall Verdict

**READY AFTER FIXES.** The proof of Theorem 2, Proposition A, and Corollary B is mathematically sound, the paper-proof vs. Lean-checked boundary is unmistakably labelled, and the literature/citation work is thorough. Fixing Findings 1–4 (all quick textual corrections) resolves the only substantive exposition and hedging issues before publishing v1.1.0.

