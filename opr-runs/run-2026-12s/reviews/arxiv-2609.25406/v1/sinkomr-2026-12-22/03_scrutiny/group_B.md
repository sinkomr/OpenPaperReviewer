# Group B: Spin absorption

### B-01: LSV excludes spurious effects

**Claim (verbatim).** "This condition is fulfilled in lateral spin-valve (LSV) architectures, where non-local detection enables a direct and unambiguous probing of spin-charge interconversion" (Introduction, p. 2)

**Internal evidence.** The switching steps follow the Py magnetization, so they are spin-related. The baselines are not reciprocal. Reciprocity requires R_MSHE(H, M_Py, M_PMA) = R_MISHE(−H, −M_Py, −M_PMA). Fig. 3c red at +H is about −30 µΩ; Fig. 3d blue at −H is about +51 µΩ. Red at −H is −73; blue at +H is +7. The offset is about 80 µΩ, nearly twice the 44 µΩ step. In Fig. 4b the analogous offset is about 35–40 µΩ.

**Literature.** Büttiker reciprocity is cited by the paper [C-006] (not opened).

**Alternatives.** A reversed voltage polarity between the two configurations would flip the step as well as the baseline, and the steps would then break reciprocity; it cannot account for the offset. Thermoelectric or instrumental offsets in a dc-type measurement would do it; the measurement mode is not stated.

**Standard practice.** State the excitation, and show that reciprocal traces overlay (P-5, P-11).

**Strongest reading.** Non-local geometry suppresses charge backgrounds but does not remove all of them here; the steps remain usable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c,d, 4b
- **Would settle it:** Full-resistance reciprocity check with the measurement mode and offsets stated.
- **Summary:** Switching steps are spin signals, but baselines violate reciprocity and are not discussed.

### B-02: Py switching fields

**Check.** Both switching steps are visible at the stated fields. Read against Fig. 3b; no alternative changes the reading.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** Both switching steps are visible at the stated fields.

### B-03: Spin diffusion length of the multilayer

**Claim (verbatim).** "Measurements from four devices yield a mean spin diffusion length of ̅̅̅̅̅̅̅ 𝜆⊥ 𝑃𝑀𝐴 = 0.31 ± 0.06 nm." (Results, p. 5; Table S1)

**Internal evidence.** Table S1 mean and standard error recompute (0.309 ± 0.056 nm). With assumed λ_Cu = 1000 nm, λ_Py = 5 nm, ρ_Py = 23 µΩ·cm, α_Py = 0.38, Eq. (S1) applied to the Fig. 3b ratio (0.043) gives 0.47 nm and to Fig. S3 (0.020) gives 0.21 nm, matching D1 and D5 (λ barely depends on the assumed values). So the arithmetic holds. The physical meaning does not follow: the stack has a 2 nm Pt cap plus 0.8 nm Pt above the first Co layer (Note 1). t_PMA = 20.5 nm equals the stack without the cap, so the cap may have been milled off; this is not stated. If the fitted 0.31 nm also held in those Pt layers, exp(−0.8/0.31) = 8 % of the spin accumulation amplitude would pass 0.8 nm and about 0.01 % would pass 2.8 nm; with a Pt value of 0.87 nm (below) the figures are about 40 % and 4 % (exponential estimates).

**Literature.** For Pt, λ = (0.61 ± 0.02) fΩm² × σ [C-003]; at 70 µΩ·cm that is 0.87 nm, two to four times the fitted values.

**Alternatives.** Interface spin-memory loss or interface conductance would be absorbed into λ under the transparent-interface assumption.

**Standard practice.** Report λρ with the interface assumption, or vary thickness (P-12).

**Strongest reading.** Spins are absorbed very strongly near the electrode surface; an effective λ of 0.2–0.5 nm describes this under the stated model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Note 1; paper: Note 2; C-003
- **Would settle it:** Absorption data against multilayer thickness and top-layer treatment; state the parameters used.
- **Summary:** An effective absorption parameter, two to four times shorter than Pt alone would give.

### B-04: Anisotropic absorption

**Claim (verbatim).** "The difference between 𝜆∥PMA and 𝜆⊥ PMA within the same device demonstrates anisotropic spin absorption in the PMA multilayer" (Note 4, p. 14)

**Internal evidence.** λ∥ = 0.283 ± 0.013 against λ⊥ = 0.203 ± 0.005 nm, about 6σ on quoted errors. The hard-axis amplitude is inferred as twice the gap between the easy-axis midpoint (≈0.0165 mΩ) and a saturated level read from a trace with about ±0.005 mΩ noise, so the quoted error looks optimistic.

**Literature.** Ni and Py show λ rising when magnetization is parallel to the spin polarization [C-005]; same direction.

**Alternatives.** A field-dependent background or Cu/Py signal change along x.

**Standard practice.** More than one device (P-10).

**Strongest reading.** D5 indicates weaker absorption for parallel polarization.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3; C-005
- **Would settle it:** Repeats on further devices with averaged hard-axis traces.
- **Summary:** One device; the hard-axis amplitude rests on a noisy trace and a common-baseline assumption.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see registry Depends on lines
- Registry changes made in this phase: none
