# Phase 3: Group C, Heat capacity, thermal conductivity and its decomposition

### C-01: Heat capacity rises with HPT

**Claim (verbatim).** "Specific heat capacity increases after HPT" (Abstract; Sec. 3.5, Fig. 7a,b)

**Internal evidence.** At 318 K: 442 (N=0) to 506 J/kg K (N=4), +14.5%. Molar mass 56.08 g/mol gives 3R/M = 24.94/0.05608 = 445 J/kg K. N = 0 sits at this value; N = 4 is 3.4R per atom. The methods give a ±5% permissible error and relative standard deviation below 5%.

**Literature.** No cited source gives a rise of this size at room temperature; [49] measured copper at 1.5–4.2 K [C-010].

**Alternatives.** Specimen mass or thermal-contact differences between HPT pieces, pan mismatch or baseline drift give offsets of this kind, nearly parallel in T as in Fig. 7a. Stored-energy release during the scan would lower, not raise, the apparent CP. None is excluded.

**Standard practice.** No sapphire or repeat-after-anneal check is reported (P-5, P-23). (P-3, P-5, P-14, P-23)

**Strongest reading.** CP measured on the HPT pieces rises monotonically with N; its magnitude is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a,b; Sec. 2, stated ±5% limit
- **Would settle it:** CP against a sapphire standard on the same pieces, before and after re-annealing.
- **Summary:** A rising trend is plotted, but the 14.5% size exceeds the ±5% accuracy stated and the 3R expectation, with no reference check.

### C-02: Heat-capacity rise ascribed to stored energy

**Claim (verbatim).** "consistent with stored defect energy" (Abstract; Sec. 3.5, p. 17)

**Internal evidence.** No stored-energy measurement (no DSC release peak is shown).

**Literature.** [49] reports a dislocation term at 1.5–4.2 K proportional to T [C-010]; it discusses stored energy and entropy but not room-temperature CP of this size. [50] was not opened.

**Alternatives.** See C-01.

**Standard practice.** A release measurement would test the link. Headline is no: no conclusion rests on the mechanism. (P-23)

**Strongest reading.** Lattice defects may raise CP modestly through altered vibrations.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a; C-010
- **Would settle it:** Measured stored enthalpy and a vibrational-entropy estimate for each N.
- **Summary:** Defects can change the vibrational spectrum and so CP slightly; stored enthalpy itself does not raise CP.

### C-03: Thermal conductivity rises from 10.3 to 14.4

**Claim (verbatim).** "The thermal conductivity increases to 14.4 W m-1 K-1 after N = 4 turns." (Abstract; Sec. 3.5, p. 16, Fig. 7c,d)

**Internal evidence.** α = 2.94 to 3.60 mm2/s (+22%). κ = αρCP: 2.94e-6 × 7904 × 442 = 10.27; 3.60e-6 × 7904 × 506 = 14.40 W/m K, so the arithmetic is right. With CP held at 442, N = 4 gives 12.6 W/m K (+22%). One disc per condition; one ρ.

**Literature.** Jin et al. report 13.7 W/m K at 300 K for coarse-grained NiCoFeCrMn [C-001], 34% above the 10.2 measured here at N = 0 and about equal to the 13.9 at N = 4.

**Alternatives.** Porosity, cracks or another defect of the particular homogenized disc, removed by HPT under 6 GPa, would give a low starting value; CP error (C-01); specimen thickness error in laser flash (α goes as thickness squared).

**Standard practice.** No replicate disc, reference specimen or per-condition density (P-24). (P-3, P-11, P-19, P-24)

**Strongest reading.** α of the HPT discs exceeds that of the homogenized disc and rises with N, so κ very probably rises; the size of the rise is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7 and caption; C-001
- **Would settle it:** α, ρ and CP on replicate discs, with a standard, and on the N = 0 disc compressed at 6 GPa without torsion.
- **Summary:** Diffusivity rises 22% in the measured discs; the 40% rise in κ also needs the unconfirmed CP rise, from a low baseline.

### C-04: κ rises with temperature through vibrational activation

**Claim (verbatim).** "the conductivity increases with increasing temperature due to the activation of vibrational modes." (Sec. 3.5, p. 16, Fig. 7c)

**Internal evidence.** κe = L0σT with σ roughly constant rises by 6.97 × 28/300 = 0.65 W/m K (N=0) and 0.69 (N=4) over 28 K. Fig. 7c rises about 0.2 (N=0) and 0.85 (N=4).

**Literature.** No source needed.

**Alternatives.** Electronic term, as above.

**Standard practice.** The split was not examined against temperature. (P-16)

**Strongest reading.** κ rises weakly with T; the phonon part is not shown to rise.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7c; Eq. 4
- **Would settle it:** σ(T) over 300–330 K and κ − LσT against T.
- **Summary:** By the paper's own Eq. 4, the electronic term accounts for most or all of the rise from 300 to 328 K.

### C-05: Electronic contribution up about 5%

**Claim (verbatim).** "a modest increase in electron transport (~5%)" (Abstract; Sec. 4.1, Fig. 9a)

**Internal evidence.** 2.44e-8 × 300 × 0.953e6 = 6.98; × 1.003e6 = 7.34 W/m K.

**Literature.** Using L0 for this alloy is common (Jin et al. use 2.45e-8 [C-001]). Grain-boundary-rich metal films can depart from L0 [C-017].

**Alternatives.** A change of L with processing would alter the ratio.

**Standard practice.** L was not measured; stated as an assumption. (P-25)

**Strongest reading.** With constant L, the electronic part rises about 5%.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. 4, Fig. 9a
- **Summary:** κe follows σ: 7.34/6.97 = 1.053, provided the Lorenz number does not change with processing.

### C-06: Phonon contribution up about 100%

**Claim (verbatim).** "a significant increase in phonon transport (~100%) after HPT processing." (Abstract; Sec. 4.1, Fig. 9a)

**Internal evidence.** At 300 K: 10.2 − 6.97 = 3.23; 13.9 − 7.34 = 6.56; ratio 2.03. With the stated 5.5% on κ alone the errors are ±0.56 and ±0.76, so the ratio is 2.0 ± 0.4. With CP(N=4) held at the N = 0 value, κ(N=4) = 13.9 × 437/500 = 12.15, κp = 4.81, rise 49%. With L = 0.9 L0, ratio (13.9 − 6.61)/(10.2 − 6.28) = 1.86. CP values at 300 K (437, 500) are read from Fig. 7a.

**Literature.** Jin et al. find κL = 6.9 W/m K in unprocessed NiCoFeCrMn [C-001], about the N = 4 value here.

**Alternatives.** Low baseline disc (C-03), CP error (C-01).

**Standard practice.** No propagation, no replicate (P-4). (P-4, P-11, P-25)

**Strongest reading.** The inferred lattice part increases; by how much is uncertain between roughly 50% and 100% or more, and relative to published annealed values it may not increase at all.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 3–4, Figs. 7, 9a
- **Would settle it:** The replicate measurements of C-03 and a low-temperature Lorenz-number determination.
- **Summary:** A rise in κ − L0σT is obtained, but its size depends on CP, the Lorenz number and one baseline disc; no uncertainty is given.

### C-07: A lower Lorenz number would reinforce the conclusion

**Claim (verbatim).** "any reduction of L below L0 would increase the inferred κp and therefore reinforce the conclusion that phonon transport is substantially enhanced by HPT." (Sec. 4.1, p. 19)

**Internal evidence.** κp(N=4)/κp(0) = (13.9 − 7.34x)/(10.2 − 6.97x), x = L/L0: 2.03 (x=1), 1.86 (0.9), 1.74 (0.8). Difference 3.7 − 0.37x: 3.33 (x=1), 3.40 (0.8).

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** State the sensitivity both ways. (P-16, P-25)

**Strongest reading.** Lower L raises κp and leaves the absolute increase nearly unchanged.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 3–4
- **Would settle it:** The sensitivity table above.
- **Summary:** Lower L raises both κp values; the absolute gap grows slightly while the fractional enhancement falls.

### C-08: Rise primarily from reduced phonon scattering

**Claim (verbatim).** "The increase in thermal conductivity in HPT-processed CrMnFeCoNi is primarily associated with reduced phonon scattering, with the phonon contribution increasing by ~100%, whereas the electronic contribution increases by only ~5%." (Sec. 5, p. 23)

**Internal evidence.** Of the 3.7 W/m K rise at 300 K, 3.33 is residual and 0.37 electronic. With CP held constant the split is 1.58 and 0.37. Sec. 4.1 says the rise cannot be attributed to reduced scattering at boundaries or dislocations and only hypothesises short-range order.

**Literature.** None opened bears on phonon scattering here.

**Alternatives.** CP error and removal of porosity raise the residual without any change in phonon scattering by the lattice.

**Standard practice.** No phonon spectroscopy, low-temperature κ or order measurement. (P-8, P-13)

**Strongest reading.** If the measurements stand, the rise is mainly in the non-electronic part.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.1
- **Would settle it:** Low-temperature κ(T) and measured vibrational density of states per N.
- **Summary:** Most of the inferred rise is non-electronic; reduced phonon scattering is inferred, not shown.

### C-09: Mean free path 0.6 to 1.1 nm

**Claim (verbatim).** "The phonon mean free path remains small on the order of 0.6-1.1 nm" (Abstract; Sec. 4.1, Eq. 5, Fig. 9b)

**Internal evidence.** 3 × 3.23/(437 × 7904 × 4416) = 0.64 nm; 3 × 6.56/(500 × 7904 × 4416) = 1.13 nm.

**Literature.** Measured moduli (G = 80, B = 143 GPa [C-004]) give a Debye-average velocity near 3540 m/s, which raises both values by a factor 1.25 (0.8 and 1.4 nm). [55], the source of 4416 m/s, was not reached.

**Alternatives.** Inputs inherit C-01 and C-06.

**Standard practice.** A grey kinetic model at this length scale is only an order-of-magnitude guide, as the paper says. (P-16, P-26)

**Strongest reading.** The effective mean free path is of order 1 nm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. 5; C-004
- **Summary:** The arithmetic reproduces and the order of magnitude holds with measured elastic moduli.

### C-10: Cahill–Pohl minimum of 2.11 W/m K

**Claim (verbatim).** "gives κmin = 2.11 W m-1 K-1." (Sec. 4.1, pp. 20–21, Eq. 6)

**Internal evidence.** Eq. 6 with n = 8.5e28: 0.806 × 1.381e-23 × 1.933e19 × (4500 + 5300) = 2.11. Xia et al. give the high-temperature CWP limit as 1.1 kB n^(2/3)(Y/ρ)^(1/2) with vs = (2vT+vL)/3 = 0.94(Y/ρ)^(1/2) [C-005], i.e. 1.1/(3×0.94) = 0.39 ≈ (1/2)(π/6)^(1/3) = 0.40 times (vL + 2vT). So κmin = 1.06 with the paper's velocities, and 1.29 with velocities from measured moduli (vT = 3.18, vL = 5.62 km/s [C-004]).

**Literature.** As above.

**Alternatives.** Another minimum model (diffuson) gives different values; the paper names Cahill–Pohl.

**Standard practice.** Use measured velocities. (P-16, P-26)

**Strongest reading.** κmin is near 1.1–1.3 W/m K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-005; C-004; paper: Eq. 6
- **Would settle it:** Correcting Eq. 6.
- **Summary:** The high-temperature Cahill formula carries a factor 1/2 that Eq. 6 omits; κmin is about 1.1–1.3 W/m K.

### C-11: Transport is near the minimum limit

**Claim (verbatim).** "comparison with the Cahill-Pohl model shows that heat transport occurs near the minimum thermal conductivity limit, where vibrational modes are strongly scattered." (Abstract; Sec. 5)

**Internal evidence.** Sec. 4.1: κp(N=4) is "about three times κmin, showing that the deformation moves phonon transport away from the strongly scattered minimum-conductivity regime". With κmin = 1.06–1.29 (C-10): κp/κmin = 2.5–3.0 at N = 0 and 5.1–6.2 at N = 4.

**Literature.** Formula [C-005], velocities [C-004].

**Alternatives.** Even a κp(N=4) of 4.8 (CP held constant) is 3.7–4.5 times κmin. A larger L lowers κp; L = 1.2 L0 gives κp(N=4) = 5.1, still 4–5 times.

**Standard practice.** The abstract and conclusions state the opposite of the discussion for the processed state. (P-13, P-15, P-26)

**Strongest reading.** Only the homogenized state is within a small factor (2.5–3) of the minimum. That is a statement about the unprocessed alloy, not the claim made about the processed one, so no narrower form of the headline claim is left. Even there, 2.5–3 is about the factor Sec. 4.1 calls moved "away" from the minimum.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. 4.1; C-005; C-004
- **Would settle it:** Removing or reversing the statement, with the corrected κmin.
- **Summary:** The processed alloy's lattice value is 5–6 times the corrected minimum; the paper's own Sec. 4.1 says HPT moves it away.

### C-12: After HPT κp is about three times the minimum

**Check.** 6.56/2.11 = 3.1 as written; 6.56/1.06–1.29 = 5.1–6.2 after C-10.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4.1; C-005
- **Would settle it:** the data or source named in the check above
- **Summary:** The direction is right; with the corrected minimum the factor is about 5–6.

## Group C summary

- Verdicts: 2 Supported, 7 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-06, C-09
- Registry changes made in this phase: none
