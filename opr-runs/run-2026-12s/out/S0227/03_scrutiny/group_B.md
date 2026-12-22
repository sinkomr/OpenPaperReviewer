# Phase 3: Group B, models and interlayer interference

### B-01: FSPW reproduces only the first peak

**Check.** Fig. 3(f) shows one FSPW point at about 21 eV and none elsewhere.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(f)
- **Summary:** The FSPW curve has one peak near the first experimental one.

### B-02: Simple trLEED model fails

**Check.** Fig. 3 shows trLEED peaks near 24, 28 and 34.5 eV against 22.5, 27 and 38 eV measured, and none higher. The large z0 = 6 Å is stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(f)
- **Summary:** The plotted trLEED curve oscillates only at low energy and misses most peaks.

### B-03: Freestanding MS tracks the peaks

**Claim (verbatim).** "the MS model effectively tracks the experimental peak positions with a few notable disagreements" (Sec. IV A)

**Internal evidence.** Read from Fig. 3(f) (±1 eV): MS 21, 42, 56, 77, 128 eV; experiment 22.5, 27, 38, 45, 54, 73, 100, 125.5 eV. Offsets 1.5, 3-4, 2, 3.5 and 2.5 eV.

**Literature.** Method paper [28] not opened.

**Alternatives.** Which experimental peak pairs with the MS peak at 42 eV is ambiguous: 45 eV (3 eV away) fits as well as 38 eV (4 eV away), yet 38 eV is the one called unexplained (P-12).

**Standard practice.** A tolerance for calling a peak matched is not stated.

**Strongest reading.** Freestanding-layer multiple scattering gives resonances in roughly the right region for several peaks.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(f)
- **Would settle it:** A stated matching criterion and line-shape comparison.
- **Summary:** Five of eight peaks have an MS partner within 1-5 eV, with very different line shapes and intensities.

### B-04: In-plane scattering dominates

**Check.** The MS model improves strongly on FSPW. Without a calculation including the buffer and SiC, the relative weight of in-plane and out-of-plane scattering is not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(f)
- **Would settle it:** An MS calculation on an MLG/ZLG/SiC cluster.
- **Summary:** Plausible from the MS comparison, but no substrate-inclusive calculation measures the other terms.

### B-05: Resonances originate from interlayer interference, confirmed by MS

**Claim (verbatim).** "We identify multiple resonances in the photoemission intensity of the Dirac cone as a function of photon energy that originate from interlayer interference, confirmed with a multiple scattering model." (Abstract)

**Internal evidence.** Sec. III B models "A free-standing MLG sheet". Sec. IV A and V credit this model with most peaks and attribute only the 27, 38 and 100 eV peaks to the substrate. Read that way, "multiple resonances" means those three, and the only support the model gives is that it lacks them. A model without other layers cannot confirm an interlayer origin. Read as covering all resonances, the sentence conflicts with the paper's own freestanding result.

**Literature.** None needed: the basis is in the paper.

**Alternatives.** In-plane multiple scattering (the paper's own result), surface-barrier and two-dimensional scattering resonances (C-005) all act in an isolated layer.

**Standard practice.** Confirmation of an interlayer origin needs a calculation whose cluster contains the layers, and a comparison sample with a different interface (P-4, P-15).

**Strongest reading.** Multiple resonances exist; freestanding graphene calculations reproduce several. Interlayer interference is a hypothesis for the others (B-06).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. III B; Sec. IV A; Sec. V
- **Would settle it:** MS calculations for MLG/ZLG/SiC, and hν scans of hydrogen-intercalated quasi-freestanding graphene.
- **Summary:** The multiple scattering model is a freestanding monolayer with no second layer, so it cannot confirm that any resonance comes from interlayer interference.

### B-06: Substrate interfaces produce the 27, 38 and 100 eV resonances

**Claim (verbatim).** "We then demonstrated that electron final-state scattering from the substrate interfaces produces additional photon-energy resonances at 27, 38, and 100 eV." (Sec. V; Sec. IV A)

**Internal evidence.** The evidence is (i) absence of these peaks from the MS curve and (ii) Eq. (5) spacings (B-07). No calculation or measurement includes a substrate. The statement in Sec. IV A that the difference between data, MS and the large trLEED depth 'strongly indicates' an out-of-plane source does not follow: an incomplete model can miss peaks for other reasons.

**Literature.** The structural source cited for the spacings does not give the ones compared (C-001).

**Alternatives.** Model limits (muffin-tin potential, cluster size, no surface barrier), pairing ambiguity (38 vs 45 eV against MS 42 eV), MLG/ZLG corrugation, second-order Si 2p at 100 eV (A-03), flux normalization. None is excluded for all three.

**Standard practice.** A control without the interface, such as intercalated graphene, and a substrate-inclusive calculation (P-4).

**Strongest reading.** Three experimental peaks have no clear partner in one freestanding-layer calculation; a substrate origin is possible.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. III B, IV A, Eq. (5); C-001
- **Would settle it:** The same hν scan on quasi-freestanding graphene, and an MS calculation with ZLG and SiC.
- **Summary:** The attribution rests on absence from a freestanding model plus a one-parameter geometric formula with a free order; no substrate test was made.

### B-07: Three interlayer distances from three peaks

**Claim (verbatim).** "we find that the three experimental peaks at hν = 27 ± 1, 38 ± 1, and 100 ± 1 eV correspond to vertical distances of d = 3.49±0.06, 1.97±0.03, and 0.610 ± 0.003 Å, respectively." (Sec. IV A)

**Internal evidence.** Recomputed: k_z = sqrt(0.26247 (hν − φ − E_B + V0) − 1.703²) Å⁻¹ with V0 = 15.95 eV, φ = 4.16 eV, E_B = 0 gives d = πn/k_z = 3.49 Å at 27 eV only for n = 3, 1.97 Å at 38 eV for n = 2 and 0.61 Å at 100 eV for n = 1. With n = 1 the first two would be 1.16 and 0.99 Å. Neither n nor E_B is stated; E_B = 1.25 eV shifts the first value to 3.57 Å, beyond the quoted ±0.06. The same spacings predict other orders: for 3.48 Å (E_B = 1.25 eV) 50, 78, 112 and 153 eV; no measured peak lies at 112 or 153 eV, and 78 eV is near the MS-explained 73-77 eV. For 1.97 Å, orders 3 and 4 fall near 87 and 154 eV, where no peak is listed either.

**Literature.** Eq. (5) is Bragg-like interference; App. C itself notes that the scattering phase shift is dropped (B-10).

**Alternatives.** With eight peaks and a free integer, most peaks can be assigned a spacing near some structural value: 54 eV gives 3.35 Å at n = 4 (E_B = 1.25 eV). The match therefore has little discriminating power.

**Standard practice.** Structure determinations by photoelectron diffraction fit a full calculation over many energies or angles with a reliability factor (C-001). The quoted errors carry only the ±1 eV peak uncertainty, not V0, phase, E_B or n (P-2).

**Strongest reading.** Three peak energies are numerically consistent with three spacings for hand-picked orders; this is not a distance measurement.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eq. (5); C-001
- **Would settle it:** State the rule for n, show that all predicted orders appear, and fit a substrate-inclusive MS calculation with the spacings free.
- **Summary:** The values follow only for orders n = 3, 2 and 1, chosen without statement, with V0 adjusted and scattering phases set to zero.

### B-08: Excellent agreement with the structural literature

**Claim (verbatim).** "Our results are in excellent agreement with previous structural determinations by Razado-Colambo et al." (Sec. IV A)

**Internal evidence.** The text assigns 3.49 Å to the MLG/ZLG separation and compares it with 3.48 Å. The paper's own Fig. 1 caption quotes 3.24 Å from [20] for that separation.

**Literature.** In Razado-Colambo et al. (opened, full text) the sample is bilayer graphene; d1 = 3.24 ± 0.20 Å is buffer to first graphene layer and d2 = 3.48 ± 0.10 Å is between the two graphene layers. The 2.0 Å SiC-buffer distance was taken from theory and held in the model; 0.63 Å is the Si-C spacing shown for the SiC bilayer. They did not determine the last two [C-001].

**Alternatives.** A monolayer sample has no graphene-graphene bilayer spacing. Against 3.24 ± 0.20 Å the 3.49 ± 0.06 Å value differs by 0.25 Å (about 1.2 combined standard uncertainties), so it is not excluded but is not 'excellent' agreement; the same formula with 3.24 Å and n = 3 predicts 31.5 eV rather than 27 eV (E_B = 0).

**Standard practice.** Compare each derived value with the value for the same layer pair and say which reference values are measured.

**Strongest reading.** The derived 3.49 Å is within about 1.2 standard uncertainties of the buffer-graphene spacing in the Fig. 1 caption. Because the order n is free and was not stated, this compatibility is no independent agreement.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-07
- **Basis:** C-001; paper: Fig. 1 caption
- **Would settle it:** Redo the comparison with d1 = 3.24 Å and label the other two numbers as assumed or crystallographic.
- **Summary:** The cited 3.48 Å is the graphene-graphene spacing of a bilayer, not the graphene-buffer spacing (3.24 Å), and 2.0 Å was an input, not a result.

### B-09: Inner potential decreases with depth

**Claim (verbatim).** "This trend indicates an effective inner potential that decreases monotonically when moving spatially deeper from the MLG surface, through the ZLG interface, and into the SiC substrate." (Sec. IV A)

**Internal evidence.** Recomputed with n = 3, 2, 1, E_B = 0 and d = 3.48, 2.0, 0.63 Å: V0 = 16.2, 14.8, 10.0 eV (matches). With E_B = 1.25 eV they become about 17.4, 16.1, 11.2 eV. With the buffer spacing 3.24 Å the first becomes about 20.5 eV, and the monotonic trend changes size.

**Literature.** The 16.5 eV in [20] was a fixed input [C-001].

**Alternatives.** Wrong order, neglected scattering phase shifts or wrong reference length each move V0 by several eV.

**Standard practice.** Inner potential is fitted from k_z-periodic data over many orders.

**Strongest reading.** The single-wave formula needs different offsets for different peaks.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-07
- **Basis:** paper: Sec. IV A; C-001
- **Would settle it:** Fit one V0 and the phases to all peaks at once.
- **Summary:** The three values are what is needed to force the chosen orders and reference lengths, not a measured depth profile.

### B-10: Scattering phase shift neglected

**Claim (verbatim).** "we approximate ψj (θj ) ≈ 0 given the light elements composing our sample (ZC = 6, ZSi = 14)." (App. C)

**Internal evidence.** No calculation of ψ is shown, although the MS code used in the paper computes the phase shifts that would test it.

**Literature.** Fadley's review was not opened (C-012). The statement here rests on general scattering theory: at tens of eV the phase of the scattering amplitude of C is not negligible compared with 1 rad. This is judgement, not a verified source.

**Alternatives.** A phase ψ changes the condition to 2 d k_z + ψ = 2πn. For d = πn/k_z, ψ = 1 rad changes d by 1/(2 k_z), about 0.19 Å at k_z = 2.7 Å⁻¹, three times the quoted ±0.06 Å.

**Standard practice.** Phase shifts are included in quantitative photoelectron diffraction [C-001 uses multiple scattering potentials].

**Strongest reading.** The geometric phase alone is a leading-order estimate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: App. C
- **Would settle it:** Compute ψ(E, θ) for C and Si and include it.
- **Summary:** Small atomic number does not make low-energy electron scattering phases small, and no estimate is given.

### B-11: Geometric phase term

**Check.** With r = d/cos θi and θ = π − 2θi, k r (1 − cos θ) = 2 d k cos θi. The derivation in (C4) uses k_o sin θo = k_i sin θi correctly. It gives the geometric term only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. C
- **Summary:** The algebra is correct for specular reflection from a plane below the emitter.

### B-12: Contrast with scattering resonances

**Check.** The abstract of [32] describes scattering resonances in graphene's band structure above the vacuum level [C-005]; these are final states and appear at fixed final energy, hence at photon energies that depend on binding energy. They are therefore an alternative for the observed peaks, not a separate initial-state effect. [33] and [34] were not opened.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** Test whether each peak stays at fixed kinetic energy across binding energies.
- **Summary:** Nazarov et al. describe resonances of states above the vacuum level, which act on the final state.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 5 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06, B-07
- Registry changes made in this phase: none
