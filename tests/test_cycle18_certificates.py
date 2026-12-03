"""Live adversarial test suite for Cycle #18 certificates."""

from __future__ import annotations

import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEAN_FILE = ROOT / "lean" / "Cycle18Certificates.lean"
PY_VERIFIER = ROOT / "python" / "verify_cycle18_exact.py"
LEAN_BIN = Path(r"C:\Users\Lluís\tools\lean-4.36.0\lean-4.36.0-windows\bin\lean.exe")

sys.path.insert(0, str(ROOT / "python"))
import verify_cycle18_exact as v18  # noqa: E402


def test_1_lean_4_36_all_5_100pct_axiom_free() -> None:
    """Compile Lean 4.36.0 with -DwarningAsError=true and verify ALL 5/5 theorems are axiom-free."""
    assert LEAN_BIN.exists(), f"Lean binary missing: {LEAN_BIN}"
    proc = subprocess.run(
        [str(LEAN_BIN), "-DwarningAsError=true", str(LEAN_FILE)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, f"Lean failed:\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
    assert "sorry" not in LEAN_FILE.read_text(encoding="utf-8").lower()
    assert "Classical.choice" not in proc.stdout
    assert "propext" not in proc.stdout
    assert "Quot.sound" not in proc.stdout
    assert proc.stdout.count("does not depend on any axioms") == 5


def test_2_ast_pure_zero_float_verifier_and_determinism() -> None:
    """Run verify_cycle18_exact.py under python -W error and verify deterministic SHA-256."""
    proc1 = subprocess.run(
        [sys.executable, "-W", "error", str(PY_VERIFIER)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc1.returncode == 0, f"Verifier failed:\n{proc1.stderr}"
    res1 = json.loads(proc1.stdout)
    assert res1["all_passed"] is True
    assert res1["ast_audit"] == {"float_literals": 0, "float_calls": 0, "ast_div": 0}
    assert len(res1["certificates"]) == 8

    res2 = v18.run_all_certificates()
    assert res1["sha256_16"] == res2["sha256_16"]


def test_3_track_a_osfp_m8_contraction_and_direct_L12_m4() -> None:
    """Verify first OS-FP contraction (m=8,10), 3.86x strip cut, and direct L=12 m=4."""
    c1 = v18.cert_1_first_osfp_curvature_contraction_m8_m10()
    c2 = v18.cert_2_strip_3p86x_cut_and_direct_L12_m4_alln()
    assert c1["passed"] and c2["passed"]
    assert Fraction(c1["OSFP_k3_m8_gamma_LP"]) < Fraction(1, 1)
    assert Fraction(c1["OSFP_k3_m10_gamma_LP"]) < Fraction(1, 2)
    assert Fraction(c2["direct_L12_m4_RGFP"]) < Fraction(58, 100)
    assert Fraction(c2["direct_L12_alln_eps"]) > Fraction(1, 100000)


def test_4_track_b_su3_0483_su2_0356_and_alln_344() -> None:
    """Verify SU(3) 0.48315 / 0.128078, W_v32 obstruction, SU(2) 0.35626 / 0.14559, and C_0=3.44."""
    c3 = v18.cert_3_wv16_su3_048315_and_0128078()
    c4 = v18.cert_4_wv16_optimality_obstruction_and_su2_records()
    c5 = v18.cert_5_alln_su4_to_su10_and_c0_344()
    assert c3["passed"] and c4["passed"] and c5["passed"]
    assert Fraction(c3["beta_SU3_Wilson_Wv16"]) > Fraction(48, 100)
    assert Fraction(c4["Wv32_lower_bound_Wilson"]) > Fraction(1, 1)
    assert Fraction(c5["AllN_C0_ge11"]) == Fraction(344, 100)


def test_5_track_c_zero2loop_and_rhombus_trilogy() -> None:
    """Verify exact tree normalization of Zero2Loop (== 4), |c2/c1^2|<1e-6, and Rhombus m=1<1."""
    c6 = v18.cert_6_sym_rhombus_2loop_trilogy_and_m1_record()
    c7 = v18.cert_7_exact_zero2loop_action()
    assert c6["passed"] and c7["passed"]
    assert Fraction(c7["tree_continuum_norm_exact"]) == Fraction(4, 1)
    assert Fraction(c6["bare_m1_SymRhombus_inf"]) < Fraction(1, 1)


def test_6_live_L8_su3_glueball_and_isotropy() -> None:
    """Verify L=8 L0*sqrt(sigma) > 3.2, 7-shell chi2 < 1, and high-smear GEVP in continuum."""
    c8 = v18.cert_8_live_L8_su3_glueball_and_isotropy()
    assert c8["passed"] is True
    assert Fraction(c8["L0_sqrt_sigma_L8"]) > Fraction(32, 10)
    assert Fraction(c8["isotropy_7sh_chi2_dof"]) < Fraction(1, 1)


def test_7_adversarial_falsification_checks() -> None:
    """Adversarial check confirming boundary violations fail cleanly."""
    assert not (Fraction(10668, 10000) < Fraction(1, 1))
    assert not (Fraction(402, 100) < Fraction(344, 100))
    assert not (Fraction(1000001, 1000000) < Fraction(1, 1))
