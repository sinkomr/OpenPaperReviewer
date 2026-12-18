# Group B: Identification of the IX and of hole transfer (Fig. 1)

### B-01: DFT gives a type-II MoSe2/PEA alignment with Γ(PEA) valence band and K(MoSe2) conduction band

**Check.** Fig. 1c shows the PEA valence-band maximum at Γ (0 eV) and the MoSe2 conduction-band minimum near the K label at ≈ 1.38 ± 0.03 eV; the MoSe2 valence-band top lies ≈ 0.14 ± 0.04 eV below the PEA maximum (read from the 600 dpi crop). The type-II ordering is therefore what the calculation shows. Caveats the claim needs: the offset is small against the typical error of PBE band alignments, no spin–orbit treatment is stated in Methods (p. 8), the model holds one 19.9 × 8.7 Å supercell with a 3.6% mismatch, and the PEA layer count of the model is not given (the experimental flake is ~65 nm). A type-II alignment is the accepted picture for these stacks (the paper's refs. [14]–[16]), so the claim as a calculated result stands.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 1c shows the stated ordering; a 0.14 eV offset from PBE is qualitative.

### B-02: A broad emission peak near 1.45 eV appears in the heterostructure

**Check.** Visible in Figs. 1d and 2a (peak ≈ 1.44 eV in Fig. 2a, ≈ 1.47 eV in Fig. 2d at higher power), on the low-energy side of the MoSe2 intralayer lines, absent from the MoSe2 and PEA spectra.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A plain spectral observation shown in three panels.

### B-03: The ~1.45 eV band is IX emission

**Claim (verbatim).** "attributed to IX emission according to previous reports" (p. 3; Fig. 1d)

**Internal evidence.** (i) The band exists only where MoSe2 and PEA overlap (Figs. 1b, 1d). (ii) The MoSe2 intralayer lines in the heterostructure are weaker than on the monolayer by roughly 4–6 times (Fig. 2a: the monolayer X⁻ and X⁰ peaks are ≈ 330 and 820 counts, the heterostructure lines stand ≈ 140–200 counts above the IX tail; ≈ 4 times in tail-subtracted integrated area; Phase 7 reading, the earlier 7–10 times did not follow from these counts), consistent with charge transfer. (iii) TRPL shows 4.2 ± 0.3 ns and 43 ± 2 ns (Fig. 1e), long against the ps intralayer lifetimes. (iv) A blueshift of ≈ 80 ± 20 meV with power (Fig. 2b). (v) PLE resonances of both layers (Fig. S2) and TA hole transfer (Figs. 1f, 1g, S4) are in the supplement or are weak in the printed figure (see B-04, B-08). (vi) The DFT gap at Γ→K is 1.38 eV against 1.45 eV observed (B-01).

**Literature.** [6] is the source of the criteria (resonant PLE enhancement, power-dependent blueshift and saturation, lifetimes long against intralayer, gate tuning) and I opened it [C-001]. Evidence (ii)–(iv) matches three of them; gate or field tuning is not offered. The attribution rests on [14], which I could not open (A-04, C-007).

**Alternatives.** Emission mediated by traps or defects of the PEA surface or the interface would also be broad, long-lived on a tens-of-ns scale, blueshift with power by state filling, and be uniform across the interface; nothing in the paper separates these from IX emission (see B-05). The authors' own mechanism (E-01) says the band is a relaxed, localized state, not a free IX.

**Standard practice.** Several independent tests of the IX character, plus a test against localized emission (P-8, P-25). Three of the five criteria are shown in the main text.

**Strongest reading.** The band is a broad, long-lived emission from MoSe2/PEA stacks that involves MoSe2 electrons and PEA holes (interlayer recombination), in line with earlier IX assignments for these stacks. Whether it is a free, localized or trap-mediated interlayer state is not resolved by this evidence and is tested under E-01 and B-05.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1b, 1d, 1e, 2a, 2b; C-001
- **Summary:** Interlayer origin is well supported by three standard tests; the free-versus-localized nature is open.

### B-04: Resonances of both layers in PLE are typical of IX emission

**Claim (verbatim).** "The presence of resonances associated with both constituent layers is a typical feature of IX emission" (p. 3; Fig. S2)

**Check.** The criterion is established: [6] reports IX PL enhanced under excitation resonant with the intralayer excitons [C-001]. The observation it is applied to (PLE peaks at ≈ 1.6, 1.85 and 2.4 eV) is shown only in Fig. S2, which was not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 3 (Fig. S2 not supplied); C-001
- **Would settle it:** Fig. S2 with the PLE spectrum, its resolution and the fraction of IX counts at each resonance.
- **Summary:** Criterion sound; the PLE data are in the missing supplement.

### B-05: Uniform IX emission rules out defect-related localized emission

**Claim (verbatim).** "indicates that IX emission is rather uniform across the entire heterostructure region, excluding defect-related localized emission as its origin" (p. 3; Fig. 1b)

**Internal evidence.** One PL intensity map of ≈ 1.45 eV, a colour scale from 0 to 1 without units, across the part of the stack outlined by the blue rectangle (Fig. 1b, right). The map is smooth and flat over the heterostructure area. The pixel size is not given; the excitation spot is ≈ 1.2 µm (Methods).

**Literature.** Not applicable.

**Alternatives.** A defect or trap population spread evenly over the interface (halide vacancies or organic-cation defects of the PEA surface, Se vacancies of MoSe2, interface contamination) would also give a uniform map: uniformity at the micrometre scale excludes micro-scale inhomogeneities (bubbles, edges, contamination clusters, flake steps) but not any uniformly distributed trap or point-defect population. No density-dependent saturation test (a trap-related band saturates at a lower power than an intrinsic IX) or comparison with a deliberately defective interface is given.

**Standard practice.** To exclude defect-related emission one normally shows power saturation, or a comparison between samples with different defect densities (P-8).

**Strongest reading.** At micrometre scale the emission is spatially homogeneous across the overlap region, which excludes localized emitters on that scale. The map says nothing about an evenly distributed defect population.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b (right), p. 3; Figs. 1e, 2a, 2b; C-001
- **Would settle it:** the integrated IX intensity against excitation power over four decades (saturation behaviour), and IX PLQY on samples of deliberately different interface cleanliness.
- **Summary:** The map excludes micro-scale inhomogeneity (the criterion used in [6]), not uniformly distributed defects; the interlayer origin stands on B-03, the nature of the state is tested under E-01.

**Severity (Phase 7).** First rated Major; lowered to Minor in Phase 7. The sentence is the paper's use of the uniformity criterion of [6] (opened: a defect origin "would result in sample-dependent XI properties with non-uniform spatial dependence"), and the review's own B-03 (Supported) rests on the lifetime, intralayer quenching and power shift of Figs. 1e, 2a and 2b, p. 3. Narrowing the sentence to uniform at micrometre scale leaves every conclusion standing as written; whether the band is a free, trapped or trap-mediated interlayer state is carried by E-01 (Major).

### B-06: The blueshift with power is dipole repulsion of IXs

**Claim (verbatim).** "the IX emission peak undergoes a continuous blueshift, which is attributed to the dipole-dipole repulsion resulting from the permanent vertical dipole moment of the IX" (p. 3; Figs. 2b, S3)

**Internal evidence.** Fig. 2b: the peak moves from ≈ 1.42 eV near 0.6 µW to ≈ 1.5 eV near 100 µW, ≈ 80 ± 20 meV over ≈ 2.2 decades.

**Literature.** A power-dependent blueshift of the IX line is the standard behaviour in MoSe2/WSe2 [C-001]; [19] studies repulsive and attractive IX–IX interactions in free-standing heterobilayers, where "only repulsive interactions have been reported experimentally so far" [C-006]. Sizing the effect: a parallel-plate estimate ΔE = e² n d/(ε0 ε) with d = 1 nm and ε = 4 gives ≈ 45 meV per 10¹² cm⁻² (assumptions: capacitor geometry, d and ε uncertain by about a factor 2). A steady-state density n = G τ of ≈ 6 × 10¹⁰ to 1.2 × 10¹² cm⁻² at ~1 µW follows from 88 W cm⁻² (1 µW in a 1.2 µm spot) of 633 nm light, an assumed 5–10% absorption in MoSe2 and a 4–43 ns lifetime; a shift of ~80 meV corresponds to ≈ 2 × 10¹² cm⁻² on that scale, so the order of magnitude is compatible if the density rises about 1.5–30× toward 150 µW (sublinear, with annihilation). The absorption value is my assumption and moves the density proportionally.

**Alternatives.** State filling of a distribution of localized or trap states also blueshifts a broad band with power, and is the usual reading for broad donor–acceptor-type emission. The paper's own picture of a localized self-trapped IX (E-01) would not predict a mean-field shift from delocalized dipoles; the paper does not reconcile them.

**Standard practice.** The shift's size against independent density estimates, or its field dependence, is normally shown (P-25); Fig. S3 was not supplied.

**Strongest reading.** The band blueshifts by ≈ 80 meV with power, with a size compatible with dipolar repulsion at ~10¹²–10¹³ cm⁻². Dipole repulsion is not distinguished from state filling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, p. 3; C-001; C-006
- **Would settle it:** the blueshift against measured exciton density, with a gated device (shift against field) or TRPL against power.
- **Summary:** The shift is shown and has the right size for dipoles; state filling is not excluded.

### B-07: The 43 ns decay is long and typical for IXs

**Check.** Fig. 1e shows a double exponential with 4.2 ± 0.3 ns and 43 ± 2 ns; amplitudes and the laser repetition rate are not given. IX decay times range from ≈ 1.8 ns [C-001] to components of ~10 ns and ~1 µs [C-004; 2.3 K and high field, the µs component attributed to dark excitons] in MoSe2/WSe2, so 43 ns is inside the range reported for IXs and far longer than the ps intralayer lifetimes. "Typical" is a loose word for a range of three decades; also, long ns decays are common for trap-assisted emission, so the lifetime supports but does not specify the IX assignment.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The decay and its inclusion in the IX range are as stated; "up to 43 ns" is the longer of two components.

### B-08: A PEA bleach at ~2.4 eV appears only in the heterostructure

**Claim (verbatim).** "a PEA ground-state bleaching at ~2.4 eV appears exclusively in the heterostructure region, but is absent in monolayer MoSe2" (p. 3; Figs. 1f, S4)

**Internal evidence.** Fig. 1f, 600 dpi crop: the X_A and X_B bleaches are clear, but inside the red circle labelled X_PEA (≈ 2.4–2.5 eV, 0–0.4 ps) there is only a faint pale patch no stronger than the diagonal stripe artefacts present elsewhere at 2.4–2.7 eV, on a colour scale of −4 to +9 × 10⁻³. The label X_C (the MoSe2 C exciton) sits at ≈ 2.45–2.5 eV, next to the circle. The monolayer reference is Fig. S4 and Supplementary Note 1, not supplied. "Absent in monolayer MoSe2" contains no PEA and so is not a control for the origin of a PEA feature.

**Alternatives.** MoSe2 C-exciton signal; two-photon excitation of PEA by the 35 fs pump; heating or screening. A bare-PEA control pumped at 633 nm with the same fluence is not mentioned.

**Standard practice.** The feature is shown resolved, with a line cut and a control (P-6, P-28).

**Strongest reading.** Cannot be stated from the printed figure.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 1f (printed), p. 3; Fig. S4 not supplied
- **Would settle it:** Fig. S4 with a ΔT/T line cut at 2.4 eV, and a bare-PEA reference at the same fluence.
- **Summary:** The bleach is not visible at the printed scale; evidence is in an unsupplied figure.

### B-09: The PEA bleach can only come from hole transfer

**Claim (verbatim).** "the PEA bleaching observed in the heterostructure can only arise from the transfer of photogenerated holes" (p. 3)

**Check.** The argument is that the pump (633 nm, 1.96 eV) is "~400 meV below the PEA bandgap", so PEA is not directly excited. The pump is 0.44 eV below the 2.4 eV exciton line (and further below the quasi-particle gap), so linear absorption is small, but the exclusivity ("can only") needs a bare-PEA control, a fluence series (a transfer-driven bleach scales linearly; two-photon absorption quadratically) and exclusion of the MoSe2 C exciton overlap; none is reported. Depends on B-08.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-08
- **Basis:** paper: p. 3; Fig. 1f
- **Would settle it:** the fluence dependence of the 2.4 eV bleach in the heterostructure and its absence in bare PEA.
- **Summary:** Exclusivity is asserted; hole transfer is plausible but the alternatives are not tested here.

### B-10: The faster initial decay of the MoSe2 A exciton is consistent with hole transfer

**Check.** Fig. 1g: τ1 = 0.33 ± 0.05 ps in the heterostructure against 0.61 ± 0.04 ps in the monolayer; the heterostructure has a shorter second component (2.61 ± 0.31 ps against 22.3 ± 0.8 ps for the monolayer) and a new 104 ± 16 ps tail. The statement is hedged ("consistent with"); the intralayer PL quenching in B-03 points the same way. The TA sample is hBN/MoSe2/PEA on quartz, a different stack from the PL devices. The shortening could also come from other quenching channels, which the word "consistent" allows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The faster decay is shown and matches charge transfer; it does not by itself select the carrier that moves.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-03 (C-, D-, E- groups), B-01
- Registry changes made in this phase: none
