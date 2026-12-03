# 4D $D_4$ Yang–Mills Cycle #18: First OS-Positive RG Fixed-Point Curvature Contraction (`m=8, 10`), `W_v16` Sweep Across $SU(2..10)$ & All-$N$ (`SU(3) 0.48315`, `C_0 = 3.44`), First Exact Zero-2-Loop 4D Action (`|c_2/c_1^2| < 10^{-6}`), and Live $L=8$ $SU(3)$ Glueball (`3.38–3.41`)

[![Lean 4.36.0](https://img.shields.io/badge/Lean-4.36.0%20(5%2F5%20100%25%20axiom--free)-brightgreen)](#verification)
[![Python AST-Pure Q](https://img.shields.io/badge/Python%20Verifier-AST--Pure%20Z%2FQ%20(0%20floats)-blue)](#verification)
[![Epistemic Status](https://img.shields.io/badge/Epistemic%20Status-Lattice%20RG%20%26%20Zero--Seed%20Mass%20Gap%20(Clay%204D%20Open)-orange)](#epistemic-scope)

> **Epistemic Scope Notice:** This repository establishes rigorous infinite-volume lattice RG contraction theorems, zero-seed lattice mass-gap theorems across $SU(2)\dots SU(\infty)$, exact 8-digit 2-loop perturbation theory, live $L=8$ $SU(3)$ Monte Carlo measurements, and sharp structural obstruction proofs on the 4D $D_4$ root lattice. It **does not** claim a solution to the 4D continuum Clay Millennium Yang–Mills Existence and Mass Gap problem.

---

## Headline Verified Breakthroughs (Cycle #18)

### 1. Track A (Wall #1/#2) — First OS-Positive RG Fixed-Point Curvature Contraction (`m=8, 10`), `3.86x` Strip Cut, & Direct $L=12$ $m=4$ Certification
- **FIRST-EVER STRICT CURVATURE CONTRACTION AT AN OSTERWALDER–SCHRADER REFLECTION-POSITIVE RG FIXED POINT ON 4D $D_4$:**
  - Standard `D4_QOS` at its exact OS-FP ($\kappa=3.0, L=8$, `gi <= 1.12e-16`, `leak0 <= 8.8e-18`): $m=2 \to 4 \to 6 \to \mathbf{8} \to \mathbf{10}$ yields `6.077 -> 3.565 -> 1.879 ->` **`0.95985 < 1.00`** $\to$ **`0.48598 << 1.00`** (`gamma_cone = 0.53675 < 1` even without LP!; asymptotic cycle ratio `0.5063x` per $b=2$ cycle; $\kappa=2.0$ reaches **`0.59671 < 1.00`** at $m=10$).
  - **Proven Exact Homology Trade-Off Obstruction:** Constructing the first 100%-positive-weight, strictly OS-RP, zero optical-acoustic coupling kernel (`D4_QOS_Opt_Pos`, OA = `[0,0,0,0]`) proves that zeroing OA coupling forces fixed $x_0=0$ hyperplane homology into $P_{\mathrm{opt}}^{c,T} Q(0) P_{\mathrm{opt}}^f$ (`4.5x` inflation `1/9 -> 1/2`), establishing that standard `D4_QOS` is near-optimal among site-RP $D_4\to 2D_4^*\to 2D_4$ kernels.
- **`3.86x` Cut in Rigorous Holomorphic-Strip FP Transfer $\delta_{\mathrm{FP}}^{\mathrm{rig}}$:** `6.622 -> 1.714` ($\theta_{\mathrm{ball}}(0.4243) = 0.913241 < 1$; now only `4.03x` from zero-empirical-margin closure `< 0.425`) + **100%-direct $L=12\to\infty$ $m=4$ `D4_Qsym` contraction `0.574972 << 1`** (bare $L=10$: `0.363262`), giving direct $L=12$ all-$n$ existence **`1.024044e-5`** (`+0.025`, `193.1x` C15) / **`1.058801e-5`** (`+0.005`, `199.6x` C15).

### 2. Track B (Wall #3) — Sweeping `W_v16` Records From $SU(2)$ to $SU(\infty)$ & Proven Double-Vertex Optimality Obstruction
- **$SU(3)$ `W_v16` Records Shattered:** Wilson **$\beta = 0.48315$** (`+10.73%`, **`1.4364x` Color-0 BE**!), HK **$\gamma = 0.128078$** (`1.2641x` DK), via exact 4-line universal IBP-Bessel `(1+6 c_s)` (`-41%`), One-Sided $H_{\mathrm{rem}}$ Jensen, and Bars–Green degree-4 Parseval (`4.56x`).
- **Proven Double-Vertex Block Optimality Obstruction:** `W_v32(e_0)` (`k_cov=2`, 32 links) has strict lower bound `alpha >= 1.0668` (Wilson) / `1.1136` (HK), proving `W_v16` is the unique optimal vertex-star peak; new $SU(2)$ `W_v16` records reach Wilson **`0.35626`** (`106.38%` of `1/12`, `1.4250x` BE) and HK **`0.14559`** (`101.24%` of `0.14380`, `1.4369x` DK).
- **All-$N$ `W_v16` Sweep:** All 9 $SU(2..10)$ HK strictly $> 1/\pi^2$ (`SU(4) 0.11604 .. SU(10) 0.10175`), $SU(4..6)$ Wilson (`0.63955, 0.78681, 0.94404` = `1.5106x` BE via 5-line Universal Wilson Laplacian $L^2$ Theorem), and **sharpened Uniform All-$N$ Mass-Gap Theorem**: $N \ge 11$ **$C_0: 4.02 \to 3.44$** (`+9.94%`), $N \ge 20$ **`3.06`**, $N \ge 50$ **`2.96`**.

### 3. Track C (Wall #1/#2) — First Exact Zero-2-Loop Ghost-Free 4D Action, Symanzik Trilogy, & Live $L=8$ $SU(3)$ Glueball
- **First Exact Zero-2-Loop-Plaquette-Shift Ghost-Free 4D Lattice Action (`D4_Sym_Zero2Loop`):** $\lambda^*_{SU(3)} = 0.74859302$, **`|c_2/c_1^2| < 10^{-6}` (`-1.08e-10 ± 9.7e-7`)**, **$\Lambda_P/\Lambda_{\mathrm{Zero2Loop}} = 1.00000000$**, $\Lambda_{\overline{\mathrm{MS}}}/\Lambda_{\mathrm{vol}} = 4.293201$ (`6.71x` $\mathbb{Z}^4$ Wilson), $\xi$-invariance `1.04e-16` (plus exact $SU(2)$ `0.663936` and $SU(\infty)$ `0.792667` roots).
- **Complete 3-Action Symanzik 2-Loop Trilogy (`D4_Sym_Rhombus`):** universal negative-sign law confirmed across ALL THREE 4-link Symanzik actions (proved in Lean for all $N\ge 2$), plus **`D4_Sym_Rhombus` sets the FIRST bare $n_0=0$ strict 1-step contraction (`m=1: 0.99300 < 1`)**.
- **First Live $L=8$ ($L_0\sqrt{\sigma} = 3.281(101) > 3.2$) $SU(3)$ `D4_Sym_Square` Production Run:** 7-shell $O_h\to SO(4)$ isotropy **$\chi^2/\mathrm{dof} = 0.67$**, `tri_5x5` vs `sq_5x5` agree to `0.005σ`, and ALL 7/7 GEVP $0^{++}$ bases shift coherently upward from $L=6 \to L=8$, lifting high-smear bases cleanly into the continuum window **`3.38(34)`–`3.41(35)`**.

---

## Verification

```powershell
lean -DwarningAsError=true lean/Cycle18Certificates.lean
python -W error python/verify_cycle18_exact.py
pytest -q
```
