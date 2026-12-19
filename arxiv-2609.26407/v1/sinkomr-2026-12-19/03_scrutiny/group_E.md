# Group E: Model and interpretation

### E-01: theory reproduces the α_xy peak

**Claim (verbatim).** "which we theoretically reproduce by introducing longitudinal fluctuations of spins without accounting for an exotic spin texture, a non-trivial electronic structure, or magnon- and phonon-drag effects" (Abstract; p. 6; Methods pp. 9–11)

**Internal evidence.** α_xy^SFNE = |e|Λ_xy Γ2 F(Q)/(12π² ξ0² ε0 v0) with F from Eq. (11). I recomputed F(Q = 0.5) with μ_GL = |a_GL| above T_C and 2|a_GL| below: the product with −0.025 gives −1.19×10⁻² at T/T_C = 1.0001, −0.48 at 1.035, −0.30 at 1.075, −0.21 at 1.115, −0.16 at 1.15 (×10⁻²) and −0.05 at 0.8, matching the drawn curve of Fig. 4c. Against the a = 0 data above T_C (−0.59 ± 0.26, −0.38 ± 0.26, −0.25 ± 0.33, −0.15 ± 0.24) the curve lies within about 0.5σ; against a = 0.2 (−0.23 ± 0.09 at 1.035, then −0.13, −0.07, −0.04) it lies above by about 2.7σ at 1.035 and by 1–2σ beyond. Below T_C the curve (−0.05 at 0.81 to −0.26 at 0.955) is 3–18 times smaller than the data (−0.91 to −0.45). The amplitude, which absorbs Λ_xy, Γ2, ξ0, ε0, v0, and Q are set by hand "to qualitatively discuss" (p. 11); Λ_xy is "phenomenological" (Eq. 9) and Γ2 is assumed (p. 10). The sign is fixed by the sign of the prefactor. The derivation of Eq. (10) from Eq. (8) is not shown, and the factors of T in Eq. (8) do not appear in Eq. (10). The extended-data caption refers to a non-existent Eq. (12). The one-point "peak" in the data (C-04) is what the cusp is compared with; a cusp at T_C is built into F at fixed Q.

**Literature.** The formalism follows Ussishkin [54] and Ullah and Dorsey [58] (superconducting fluctuations); the vertex analogy is from Zhang [57]. These records match; the sources were not opened, so I do not judge how well the mapping fits.

**Alternatives.** Any decaying function with two free parameters (amplitude and a scale) describes four or five points with 60–100% errors; the paper gives no goodness-of-fit and no comparison model. "Without accounting for" drag, spin texture or electronic structure describes what the model contains, not what the sample lacks.

**Standard practice.** P-29 and P-22: fix the free parameters independently or fit them with a stated statistic; show where the model fails (it does, below T_C).

**Strongest reading.** A Gaussian-fluctuation Kubo expression with one adjusted amplitude and cutoff gives a decay above T_C whose shape and size are compatible with the a = 0 data (and about 2.7σ above the a = 0.2 data); it does not reproduce the ferromagnetic side and does not predict the amplitude or the sign.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Fig. 4c; Methods p. 10–11; Extended Data Fig. 5b
- **Would settle it:** an independent determination of Λ_xy Γ2 (or the amplitude) and a fit with a stated statistic and an alternative decay law, on several samples.
- **Summary:** One adjusted amplitude and Q give a paramagnetic-side decay compatible with a = 0; below T_C and for a = 0.2 the curve does not match, and the derivation is not shown.

### E-02: why the ferromagnetic side differs

**Check.** The paper offers a T-independent Λ_xy as the probable reason for the disagreement below T_C. No calculation with a T-dependent Λ_xy is made and the disagreement is a factor 3–18 (E-01).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** a model with Λ_xy(T) tied to M_s or ρ_AHE and its comparison with the data below T_C.
- **Summary:** The explanation is a conjecture marked "probably" and is not tested.

### E-03: the Nernst effect is driven by longitudinal spin fluctuations

**Claim (verbatim).** "The Nernst effect driven by the longitudinal spin fluctuations reveals that not only the static magnetic order but also the spin fluctuations can be a driving force of the Nernst effect in magnetic materials" (Abstract; Title; p. 7)

**Internal evidence.** The case rests on (i) a tail of S_xy above the zero-field T_C (C-02), (ii) a one-point enhancement of α_xy (C-04), (iii) a model fit with adjusted parameters (E-01), and (iv) argued exclusions of drag and other mechanisms (D-02, D-04, B-04). None of these measures longitudinal spin fluctuations: there is no susceptibility, neutron or muon data, no field or composition scaling of the tail, and no measurement of ANE vs M above T_C. The title's "Observation of the Nernst effect driven by …" is an inference.

**Literature.** Fisher and Langer [53] treat resistive anomalies from longitudinal correlations; the extension to the Nernst effect is the paper's own proposal and has no outside test. Pu et al. observe S_yx = 0 above T_C in zero field [C-002].

**Alternatives.** Field-induced magnetisation; a T_C distribution (nominally pure sample at 480 K versus 577–587 K for stoichiometric MnSb [C-003]); paramagnon drag [C-001]; ordinary Nernst in the far tail; one-point statistics.

**Standard practice.** C-EVIDENCE 1 and CONTROLS 3 (P-8, P-12, P-13): for a tier-3 claim, test each ordinary alternative by measurement.

**Strongest reading.** A transverse thermoelectric response survives about 35 K above the zero-field T_C in a = 0 at 0.33 T, and a fluctuation model with adjusted amplitude is compatible with its decay; that the response is driven by longitudinal spin fluctuations is a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02, C-04, E-01, D-02, D-04
- **Basis:** paper: pp. 5–7 (no fluctuation probe); Fig. 4; C-001; C-003
- **Would settle it:** field and composition dependence of S_xy above T_C against M(H,T), and an independent probe of longitudinal fluctuations (neutron or μSR, or susceptibility) on the same samples.
- **Summary:** A weak tail above T_C and a compatible model are shown; the attribution to longitudinal fluctuations is not tested.

### E-04: another way for boosting transverse thermoelectric conversion

**Check.** The measured S_xy at the highest value is 0.095 µV/K (−0.95×10⁻⁷ V/K, 335 K, a = 0) and the part above T_C is ≤ 0.024 µV/K (498 K); α_xy peaks at about 1.1×10⁻² A K⁻¹ m⁻¹. The paper compares these with no benchmark value from the materials it cites for transverse conversion (refs. 7–17), and shows no enhancement of conversion by fluctuations: the signal at T_C is smaller than at lower T. "Boosting" and "versatile thermoelectric applications" (p. 6) are projections.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** the same quantities for the established transverse materials on the same axes, and a material where the fluctuation term exceeds the ANE term.
- **Summary:** No boost is demonstrated; the statement is a projection.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
