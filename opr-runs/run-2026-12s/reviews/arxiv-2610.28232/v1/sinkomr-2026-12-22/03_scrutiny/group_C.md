# Group C: Transport properties

### C-01: thickness from earlier depositions

**Check.** Thickness was not measured on this wafer: two values from "previous depositions" (5.3 µm centre, 3.8 µm edge) are interpolated radially (p16). Resistivity is proportional to the assumed thickness. An off-axis three-gun deposition need not give a radial profile, so position-dependent errors of order 10% cannot be excluded (assumption); spots 5, 11 and 19 differ by 1–8%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p16
- **Would settle it:** profilometry on this wafer at several positions.
- **Summary:** Thickness is borrowed from earlier runs, which limits fine resistivity comparisons.

### C-02: resistivity map

**Check.** Fig. 3c varies smoothly from 2.0e-5 to 1.0e-4 Ω cm. A Wiedemann–Franz estimate for spot 11 (derivation, electronic transport only): κ = LT/ρ = 2.44e-8 × 295 / 2.05e-7 = 35 W m⁻¹K⁻¹; with ρc ≈ 3.45e6 J m⁻³K⁻¹ (copper value, assumed), α = 1.0e-5 m² s⁻¹, close to the TGS 9.56e-6. The two measurements agree.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The trend is smooth and consistent in size with the independent TGS diffusivity.

### C-03: DC as a proxy for RF

**Check.** For ρ = 2e-7 Ω m and copper's carrier density, τ = m/(ne²ρ) ≈ 2e-15 s, so ωτ ≈ 1e-4 at 10 GHz (derivation). The paper notes that roughness and surface layers also matter (p18). References [44] and [45] were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** ωτ is far below one over the stated band.

### C-04: identical processing makes trends transferable

**Claim (verbatim).** "Since all compositions were synthesized using identical deposition parameters and characterized using the same experimental workflow, the measured trends remain internally consistent and therefore highly suitable for comparative down-selection." (p17)

**Internal evidence.** Argument only. The paper's own introduction says thick films can replace bulk "provided one can prove that changing the microstructure of all candidate materials uniformly does not alter their relative ranking" (p5). No such test is shown.

**Literature.** The paper cites work cautioning that film behaviour may not predict bulk [18]; not opened.

**Alternatives.** Microstructure, thickness and stress vary with composition and position even under one set of gun powers, and need not shift all compositions equally (P-28).

**Standard practice.** Check the ordering of a few compositions in bulk, or after annealing to a common microstructure.

**Strongest reading.** The data rank these as-deposited film positions as measured. The paper states that film values differ from bulk and that bulk validation must follow (p17, p19–20). That covers absolute values; it still asserts, untested, that the relative order reflects composition, and its conclusion names a candidate without the film caveat (p23).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p5, p17
- **Would settle it:** the same ranking repeated on bulk or annealed samples of three or more shortlisted compositions.
- **Summary:** Identical deposition does not show that microstructure leaves the ranking unchanged.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
