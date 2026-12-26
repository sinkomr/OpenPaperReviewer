# Phase 3: group B, superconducting resonators

### B-01: Highest internal quality factors

**Claim (verbatim).** "achieving quality factors as high as 8.0 × 104 in the many-photon regime and 7.5 × 104 in the single-photon regime at 4.175" (Sec. I; Fig. 2a)

**Internal evidence.** Fig. 2a R4 reads about 76e3 near 0.1 photon and 81e3 near 7e3 photons (+-1e3), matching. The values are for the best of five resonators; no fit uncertainty, measured Qc or photon-number calibration is given (P-2, P-4, P-17).

**Literature.** No outside source bears on it beyond those the paper cites; none was needed.

**Alternatives.** No competing explanation bears on the verdict.

**Standard practice.** Checklist P-2, P-4, P-17.

**Strongest reading.** R4 has Qi of about 7.5e4 to 8e4 across the measured power range.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. I; Fig. 2a
- **Summary:** R4 reads about 81e3 at high power and 76e3 at 0.1 photon.

### B-02: Coherent lifetime

**Claim (verbatim).** "The resulting Al-on-SiC resonators exhibit a coherent lifetime of 2.9 µs" (Abstract)

**Internal evidence.** 75000/(2π × 4.175e9 /s) = 2.86 us, so the arithmetic holds. It is Qi/ω from a frequency-domain fit, not a ring-down or coherence measurement, and it is one resonator: the others give 2.5, 1.6, 1.4 and 0.48 us (Sec. II). With the design Qc of 1e5 the loaded lifetime of R4 would be about 1.6 us (estimate from 1/QL = 1/75000 + 1/1e5). Sec. II does name R4 as the best and lists the others, but the Abstract and Sec. V speak of the resonators as a set.

**Literature.** No outside source bears on it beyond those the paper cites; none was needed.

**Alternatives.** No competing explanation bears on the verdict.

**Standard practice.** 'Coherent lifetime' is ambiguous between T1 and T2; neither was measured in the time domain (P-9).

**Strongest reading.** The best resonator has an internal-loss-limited photon lifetime of about 2.9 us; the set spans 0.5 to 2.9 us.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Abstract; Sec. II, second paragraph; Table I
- **Would settle it:** State it as the best internal lifetime with the range, or measure ring-down.
- **Summary:** 2.9 us is the internal-loss lifetime of the best of five resonators, inferred from Qi.

### B-03: Low-power values of the other resonators

**Claim (verbatim).** "The weakly coupled medium-geometry (c = 11 µm, g = 5 µm) resonator (R3 ) achieved about the same low-power Qi ≈ 35,000" (Sec. II)

**Internal evidence.** Fig. 2a: R3 data start near 5 photons, where the low-power points are about 33e3 to 36e3, matching the text. Neither R3 nor R1 (from about 2 photons) was measured at single-photon occupation. The text's 12,000 for R2 matches its lowest point (about 12.5e3 at 0.17 photon).

**Literature.** No outside source bears on it beyond those the paper cites; none was needed.

**Alternatives.** No competing explanation bears on the verdict.

**Standard practice.** Checklist P-12, P-15.

**Strongest reading.** R3 is about 35e3 at a few photons, which the text calls low power.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II
- **Summary:** Fig. 2a gives about 35e3 at R3's lowest powers, about 5 photons; the text says 'low-power', not single-photon.

### B-04: Bulk loss dominates wide geometry

**Claim (verbatim).** "the pronounced degradation of Qi observed for the widest geometries points to substrate-related loss as the dominant limitation" (Sec. II)

**Internal evidence.** Same-geometry pairs differ widely: R1 about 40e3 and R2 about 12e3-16e3 (both 40/17 um); R3 35e3 and R4 75e3 (both 11/5 um). That scatter is as large as any trend with width. For a CPW on a thick substrate the substrate holds about εr/(εr+1) ≈ 9.7/10.7 ≈ 0.91 of the electric energy whatever the width [C-001 gives ~90 %]; so bulk loss sets the same ceiling for all five. R4 reaching 75e3 means bulk loss is at most 1/75000; R1 and R2 then need extra loss of at least 1/40000 - 1/75000 = 1.2e-5 and 1/12000 - 1/75000 = 7.0e-5 from something else. εr of SiC (about 9.7) is a textbook value assumed here.

**Literature.** Wang et al. [C-001] show the method: loss against computed participation ratios.

**Alternatives.** Package or slot-line modes, radiation, lithography defects, coupling differences, two-port fit error: none excluded.

**Standard practice.** P-14, P-16 not met.

**Strongest reading.** The wide resonators on this chip have lower Qi; the cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II; Fig. 2a; C-001
- **Would settle it:** Several resonators per width on several chips, with participation simulations.
- **Summary:** Bulk dielectric loss is nearly width-independent and cannot by itself make wide lines worse.

### B-05: Surface TLS in narrow geometry

**Claim (verbatim).** "whereas the narrowest geometries are more consistent with surface TLS-limited behavior." (Sec. II)

**Internal evidence.** R5 rises only from about 64e3 to 69e3 over nearly five decades of photon number (Fig. 2a). Resonant TLS loss saturates with power, so a TLS-limited resonator normally shows a clear rise. There is one narrow resonator, and no TLS fit.

**Literature.** McRae et al. [C-012] describe TLS extraction from power sweeps.

**Alternatives.** Power-independent loss (substrate, radiation, quasiparticles, package) fits the flat curve as well or better.

**Standard practice.** Checklist P-6, P-15.

**Strongest reading.** R5 has Qi near 65e3 with weak power dependence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-012
- **Would settle it:** Power and temperature sweeps with a TLS-model fit on several narrow resonators.
- **Summary:** R5 shows almost no power saturation, the usual TLS signature.

### B-06: Bulk SiC versus surfaces

**Claim (verbatim).** "these results indicate that bulk SiC contributes significantly to the total microwave loss in the resonators, while the surfaces of both the SiC substrate and the aluminum films exhibit comparatively lower losses" (Sec. II)

**Internal evidence.** No bulk loss tangent, participation simulation or thickness variation is reported. Fig. 2b: R4 on untreated SiC gives about 15e3 and on the etched chip about 76e3-81e3 with the same design, so a surface-history-dependent loss of order 1/15000 - 1/76000 ≈ 5e-5 exists on untreated SiC. That is larger than the whole loss of the etched R4 (1.3e-5). Geometry evidence fails as in B-04.

**Literature.** No outside source bears on it beyond those the paper cites; none was needed.

**Alternatives.** Surface loss differs per treatment while bulk stays fixed (if the wafers are the same grade, which is not stated).

**Standard practice.** Checklist P-6, P-16.

**Strongest reading.** On untreated SiC, surface or interface condition dominates R4's loss; the split on the etched chip is unknown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-04
- **Basis:** paper: Fig. 2b; Sec. II
- **Would settle it:** Participation-ratio series on one surface preparation, or a bulk loss measurement of this SiC.
- **Summary:** The paper's treatment data show surface history changing Qi about fivefold, and no measurement isolates bulk loss.

### B-07: Intermediate width is optimal

**Claim (verbatim).** "the intermediate-geometry resonator (R4 ) achieves the highest Qi , reflecting a favorable balance between surface and substrate participation." (Sec. II)

**Internal evidence.** R3 shares R4's 11/5 um geometry, yet gives 35e3 against 75e3 (Sec. II). One high value among two cannot show a geometric optimum.

**Literature.** No outside source bears on it beyond those the paper cites; none was needed.

**Alternatives.** Device-to-device variation explains the ranking.

**Standard practice.** Checklist P-13, P-14.

**Strongest reading.** R4 is the best single device.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-04
- **Basis:** paper: Sec. II
- **Would settle it:** Replicate resonators per geometry.
- **Summary:** The other resonator with R4's geometry has less than half its Qi.

### B-08: Vortex loss excluded

**Claim (verbatim).** "µ-metal shielding suppresses stray magnetic fields well below the vortex-trapping threshold for the CPW geometries employed" (Sec. II)

**Internal evidence.** The threshold field for a centre conductor of width w scales roughly as Φ0/w², about 1.3 uT for w = 40 um (order-of-magnitude estimate: 2.07e-15 Wb / (4e-5 m)²). A single µ-metal can may or may not reach below it; no field is measured or quoted.

**Literature.** No outside source bears on it beyond those the paper cites; none was needed.

**Alternatives.** Vortices would affect the 40 um lines most, the same resonators found lossy.

**Standard practice.** Checklist P-6.

**Strongest reading.** A µ-metal shield was used.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II
- **Would settle it:** Quote the residual field, or show cooldown-field dependence.
- **Summary:** No residual field or threshold value is given.

### B-09: No piezoelectric channel in silicon

**Claim (verbatim).** "introduces an intrinsic radiation loss channel absent in non-piezoelectric substrates such as single-crystal silicon[38]" (Sec. II)

**Internal evidence.** The sentence speaks of an 'intrinsic' channel absent in single-crystal silicon, which is right for the bulk crystal. The cited ref. 38 is about the channel that devices on silicon nevertheless have at the Al interface.

**Literature.** Zhou et al. [C-002]: silicon and sapphire 'do not display piezoelectricity' in bulk, but an Al-Si interface transduces (K^2 about 2e-5 %) and is a significant qubit loss channel.

**Alternatives.** No competing explanation bears on the verdict.

**Standard practice.** Nothing beyond a clear statement is needed.

**Strongest reading.** Bulk silicon is not piezoelectric; an Al-Si interface still is, weakly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II; C-002
- **Would settle it:** Say 'bulk' and note the interface channel that ref. 38 reports.
- **Summary:** Bulk silicon has no intrinsic channel, but ref. 38 shows Al-on-silicon devices have an interface one.

### B-10: Silicon geometry trend

**Claim (verbatim).** "In contrast to silicon-based resonators[39], where wider geometries typically yield higher Qi" (Sec. II)

**Internal evidence.** The paper offers only the citation.

**Literature.** Earnest et al. [C-003] measure resonators of one design with different surface treatments; no width series. Wang et al. [C-001] note earlier positive correlation between Q and feature size.

**Alternatives.** No competing explanation bears on the verdict.

**Standard practice.** Nothing beyond a clear statement is needed.

**Strongest reading.** Wider CPWs usually have higher Q when surface loss dominates; the cited source does not itself show it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II; C-001; C-003
- **Would settle it:** Cite a width-dependence study.
- **Summary:** The trend is known, but ref. 39 compares surface treatments at one design.

### B-11: Factor of four

**Claim (verbatim).** "The quality factor of R4 improves by a factor of 4 after treatment (1) compared to treatments (2) and (3) as shown in Fig. 2(b)." (Sec. II; Fig. 2b caption)

**Internal evidence.** Read from Fig. 2b: etched/untreated = 80/15.5 ≈ 5.2; etched/overtreated ≈ 80/38 = 2.1 at about 15 photons and 81/58 = 1.4 at 1e4. No single factor of 4 covers both. Single-photon data for the overtreated R4 are not plotted.

**Literature.** No outside source bears on it beyond those the paper cites; none was needed.

**Alternatives.** No competing explanation bears on the verdict.

**Standard practice.** Checklist P-11, P-12.

**Strongest reading.** The etched chip beats both controls, by different factors.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** Quote each ratio at a stated photon number.
- **Summary:** Fig. 2b gives about 5 against untreated and 1.4 to 2.1 against TMAH-only.

### B-12: Same trend for all resonators

**Claim (verbatim).** "Fig. 2(c) further shows Qi measurements at the single-photon limit for five resonators subjected to different surface treatment processes where all the resonators showcase the same trend." (Sec. II)

**Internal evidence.** Fig. 2c gives (1e4): untreated 6.0, 2.0, 1.8, 1.6, 1.5; etched 7.6, 6.7, 4.1, 3.4, 1.7; overtreated 3.8, 3.4, 1.9, 0.9, 0.4. The highest untreated point exceeds three of the five etched points. Without resonator labels no per-resonator trend can be read.

**Literature.** No outside source bears on it beyond those the paper cites; none was needed.

**Alternatives.** No competing explanation bears on the verdict.

**Standard practice.** Checklist P-12, P-14.

**Strongest reading.** The etched set is higher on average than the other two.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** Label or connect points by resonator.
- **Summary:** Points are not labelled by resonator and the three sets overlap.

### B-13: Surface preparation matters

**Claim (verbatim).** "in the low-power regime, the internal quality factor Qi of the CPW resonators on this platform is sensitive to the surface preparation and treatment history of the SiC substrate" (Sec. II)

**Internal evidence.** R4 differs by up to fivefold between chips, more than the same-geometry scatter on the etched chip (about twofold). Each treatment is one chip. The etched chip also had PECVD oxide, plasma and a 5 % HF dip that neither control had, and film growth itself may alter the surface.

**Literature.** Earnest et al. [C-003] find an HF-containing clean raises silicon resonator Qi, so the HF dip is a live explanation.

**Alternatives.** Chip-to-chip packaging or film-deposition variation; HF oxide removal.

**Standard practice.** Checklist P-5, P-13.

**Strongest reading.** Qi differed substantially between chips with different histories; surface history is a likely cause.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-003
- **Would settle it:** Replicate chips, plus an HF-only control.
- **Summary:** One chip per treatment; the R4 difference is large but confounded.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
