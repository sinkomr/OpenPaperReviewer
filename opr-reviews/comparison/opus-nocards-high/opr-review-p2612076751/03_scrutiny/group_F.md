# Group F: Band-structure calculations

Re-read before this group: Sec. II (calculation details), Sec. IV, Figs. 6-8 (rendered at 150 and 300 dpi), SI Fig. S7.

Facts used throughout this group:

- Calculations: VASP, GGA and MBJGGA, GGA+U with Ueff = 8 eV on Dy 4f, SOC included, 600 eV cutoff, 16x16x16 k mesh, "equilibrium lattice parameter obtained via geometry optimization" (Sec. II). The optimized lattice parameter is not stated, and no experimental lattice parameter is reported anywhere in the paper (no powder or single-crystal XRD; Q-3).
- With the MBJ potential (nonmagnetic) the gap goes from 27 meV to 0.25 eV when the lattice parameter is reduced by 1% (F-03); with GGA the band order changes from inverted to trivial for the same 1% (Sec. IV). The result therefore turns on a lattice parameter that is not given and that GGA optimization typically overestimates by about 1% for such compounds.
- The magnetic calculations are ferromagnetic (collinear, fully polarized 4f), while the compound is antiferromagnetic below 2.2 K and only partly polarized at the AMR fields (about 4-7 muB/f.u. against 10 muB, A-06).
- Fig. 7 shows only a short path L-Gamma-X (-0.15 to 0.15 eV); with the magnetization along a given direction the three X points are no longer equivalent, and which X is plotted is not stated.

### F-01: MBJ nonmagnetic gap of 27 meV

**Check.** Fig. 6(a) shows a gap at Gamma between the s-type and p-type bands of a few tens of meV, consistent with the stated 27 meV. As a report of the calculation the claim holds; its sensitivity to the lattice parameter is F-06. The term "Dirac point" used later for a quadratic band touching at Gamma (Sec. IV, F-04) is loose terminology, not a problem for this claim.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-02: Trivial band order, as found for LuPtSb [16]

**Claim (verbatim).** "A topologically trivial band order is predicted (the s-type Γ6 states are located above the p-type Γ8 bands), similarly to the recent findings for LuPtSb [16]." (Sec. IV)

**Internal evidence.** Fig. 6(a) shows red (s) states above blue (p) states at Gamma, a trivial order, as stated.

**Literature.** Only the abstract of ref. [16] (Al-Sawai et al., 2010) could be read [C-008]; it covers 28 half-Heuslers including LuPtSb and relates the band-inversion strength to the lattice parameter, but it does not state whether LuPtSb is trivial. Another study of the same family using an MBJ-type functional lists LuPtSb among nine "possible candidates for topological insulators or topological metal" [C-007], which points the other way. The paper also calls a 2010 paper "recent".

**Alternatives.** Not applicable.

**Standard practice.** Cite the specific result (table or figure) for LuPtSb.

**Strongest reading.** The calculation gives a trivial order for DyPtSb; whether ref. [16] finds the same for LuPtSb could not be checked, and another study finds LuPtSb a nontrivial candidate.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-008; C-007
- **Would settle it:** the LuPtSb entry of ref. [16], in full text.

### F-03: 1% smaller lattice parameter widens the gap to 0.25 eV

**Check.** Fig. 6(b) shows a gap of about 0.25 eV at Gamma with the trivial order. As a report of the calculation the claim holds. That a 1% change multiplies the gap by nine is itself the main caveat on F-06.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-04: GGA gives zero gap with inversion

**Check.** Fig. S7(a) shows a band touching at Gamma at EF with s character below p, an inverted order, as stated; Fig. S7(b) (1% smaller lattice parameter) is trivial. As a report of the calculation the claim holds. "Dirac point" is a loose name for a quadratic touching of Gamma8 bands, not a linear crossing.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-05: FM MBJ calculation: partial inversion, 15 meV gap, near the boundary

**Check.** Fig. 6(c) shows spin-split bands near Gamma with mixed s/p character and a small gap; Fig. 6(d) (1% compressed) is trivial with about 0.11 eV gap. The calculation outputs are as described. "Close to the boundary" is a fair description of what the set of calculations shows (a 1% change of lattice parameter, or a change of functional, flips the order); this is the basis of G-03.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-06: DyPtSb is a narrow-gap semiconductor

**Claim (verbatim).** "The results of ab-initio electronic band structure calculations revealed that the compound is a narrow-gap semiconductor" (Abstract)

**Internal evidence.** Of the eight calculations shown (GGA and MBJ, NM and FM, equilibrium and 1% compressed; Figs. 6, S7), the MBJ ones give a gap (27 meV, 0.25 eV, 15 meV, 0.11 eV), the GGA equilibrium ones give zero gap with inversion. The headline result therefore depends on the functional, and within MBJ on a lattice parameter that is not given (Sec. II) and that changes the gap ninefold for 1% (F-03). The text itself is more guarded: "the calculated electronic structure is sensitive to the exchange-correlation functional and magnetic polarization" and "the GGA and ferromagnetic calculations place DyPtSb close to a band-inversion instability" (Sec. III.D); the conclusion describes it as "a low-carrier, narrow-gap semimetal or semiconductor-like state". The experiments show a conductor with about 10^18 cm^-3 holes and nearly temperature-independent resistivity (B-02), which a 27 meV gap is consistent with only if EF lies in the valence band through doping; Fig. 7(c) indeed shows EF crossing the valence band for M || [011].

**Literature.** The strong dependence of half-Heusler band order on functional and lattice parameter is well known [C-007], which also states that MBJ-type results depend on the lattice constant, and uses experimental ones.

**Alternatives.** With the experimental lattice parameter (not measured here), the MBJ gap could be anywhere from zero to a few hundred meV; GGA gives a zero-gap inverted state.

**Standard practice.** State the lattice parameter used and compare it with experiment; report the gap as a function of lattice parameter; say that MBJ is chosen and why (P-14, P-27).

**Strongest reading.** MBJ calculations at the GGA-optimized lattice parameter give a narrow-gap semiconductor, while GGA gives a zero-gap inverted state; which is correct for DyPtSb depends on the lattice parameter and functional and is not settled by the paper.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II, calculation details; Figs. 6(a),(b); Fig. S7(a); Sec. III.D, p. 7; C-007
- **Would settle it:** the measured lattice parameter and MBJ (or hybrid-functional) calculations at that value.

### F-07: Valence-band anisotropy and sensitivity to magnetization

**Claim (verbatim).** "showing pronounced anisotropy of valence bands and strong sensitivity to magnetic polarization" (Abstract); "different directions of magnetization lead to a pronounced evolution of the valence-band maximum as well as shifts in the position of EF." (Sec. IV)

**Internal evidence.** Fig. 7(a) overlays the MBJGGA+U FM bands for M || [001], [011], [111]: near Gamma the top valence band differs by tens of meV between directions and lies above EF for [011] and near EF for the others; comparing Fig. 6(a) (NM) with 6(c) (FM) shows a spin splitting of the valence bands of comparable size. As a description of the calculated bands both parts hold. Caveats: the k path is short (L-Gamma-X, one X point only, unspecified); the calculations are FM with fully polarized 4f moments and one value of Ueff (8 eV); "strong" sensitivity is shown for full polarization, not for the partial polarization of the measurements.

**Literature.** Not needed for a calculation output.

**Alternatives.** Not applicable.

**Standard practice.** Show all inequivalent X points for each M direction and a Ueff dependence (optional for this claim).

**Strongest reading.** In FM MBJGGA+U calculations the valence bands near Gamma depend noticeably on the magnetization direction and on the presence of polarization.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(a)-(d); Fig. 6(a),(c)

### F-08: Band anisotropy can account for the transport anisotropy

**Claim (verbatim).** "A comparison of the valence-band structure for the [001], [011], and [111] directions [Figs. 7(b)-(d)] reveals a strong anisotropy of the electronic bands, which can account for the observed transport anisotropy." (Sec. IV)

**Internal evidence.** No transport quantity (conductivity tensor, Fermi-surface averages, AMR) is calculated from the bands; the link is asserted. In the AMR geometry (I || [010], M in the (010) plane, D-01) the magnetization passes [001], [101] and [100]. [001] and [100] are equivalent in a cubic crystal, so the bands for [001] cannot differ between theta = 0 and 90 degrees and cannot produce the two-fold term; the [001] against [011] (equivalent to [101]) comparison is relevant only to the four-fold term; [111] is not in the rotation plane. The calculations are FM, the measurements are below and above an AFM transition. The paper itself says "a detailed description of the Fermi surface evolution under magnetic field is beyond the scope of the present work" and the announced Sec. S6 on Fermi surfaces is missing.

**Literature.** In a cubic Td crystal with current along a cube axis and M perpendicular to it, no second-order (two-fold) term is allowed [C-011].

**Alternatives.** The two-fold term is likely extrinsic (D-03); the four-fold term could come from band anisotropy, from anisotropic magnetic scattering, or from both.

**Standard practice.** A Boltzmann-transport calculation of rho(theta) from the bands for the actual geometry, or at least a symmetry analysis that maps the band changes to the measured harmonics (P-8, P-23).

**Strongest reading.** The calculated bands depend on the magnetization direction, which is a possible source of the four-fold AMR; no calculation links them to the measured anisotropy, and they cannot account for the two-fold part.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7; Fig. 3(a); Sec. IV, p. 9; C-011
- **Would settle it:** a calculated rho(theta) for I || [010] and M rotating in the (010) plane, from the MBJGGA+U bands.

### F-09: Smaller Ueff cannot move the 4f states away from EF

**Check.** The statement is given without any figure, table or range of Ueff values (P-11, P-27). Only Ueff = 8 eV is shown (Fig. 8). The statement may well be true, but nothing in the paper shows it.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV, p. 9; Sec. II
- **Would settle it:** the DOS for two or three smaller Ueff values in the SI.

### F-10: DOS consistent with optics and with low-carrier narrow-gap behaviour

**Claim (verbatim).** "the absence of a broad linear frequency dependence in σ1(ω) and the low density of states near EF indicate that the low-energy excitations in DyPtSb are markedly different from those reported for Dirac-like half-Heusler compounds [46] and are consistent with the low-carrier narrow gap semiconducting behavior inferred from transport measurements." (Sec. IV)

**Internal evidence.** Fig. 8 shows a very small DOS at EF in the FM MBJGGA+U calculation and the optics show no linear sigma_1 (E-07). "Consistent with" holds in the weak sense. But (i) the transport was not inferred to be narrow-gap semiconducting: the resistivity changes by only about 2 between 2 and 300 K and no activation gap is extracted (B-02), and the conclusion calls it "semimetal or semiconductor-like"; (ii) a low DOS at EF also describes GdPtBi, the Dirac-like comparison compound, so it does not distinguish the two; (iii) the absence of linear sigma_1 does not show the bands are different (E-08).

**Literature.** GdPtBi is itself a low-carrier semimetal [C-001].

**Alternatives.** As in E-08.

**Standard practice.** A calculated sigma_1 from the bands compared with the data (P-13).

**Strongest reading.** The calculated DOS and the measured sigma_1 are both compatible with a low-carrier narrow-gap or semimetallic state; they do not distinguish it from a Dirac-like state with EF away from the crossing.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; Fig. 4(b); Fig. 2(a); C-001
- **Would settle it:** a calculated sigma_1(omega) compared with Fig. 4(b).

## Group F summary

- Verdicts: 5 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-04, F-05, F-06 (G-03), F-07 and F-08 (D-08, G-01)
- Registry changes made in this phase: none
