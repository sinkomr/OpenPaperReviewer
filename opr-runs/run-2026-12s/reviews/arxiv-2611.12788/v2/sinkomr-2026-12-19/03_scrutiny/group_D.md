# Group D: Magnetic evidence and reduction conditions

### D-01: Superconductivity in directly and indirectly reduced crystals

**Check.** Fig. 3c and SM8a,d show diamagnetic onsets near 18 K for crystals from direct-contact ampoules (to -0.63 at 50 Oe) and from the indirect ampoule (to -0.70 at 50 Oe).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both reduction routes give crystals with a diamagnetic onset near 18 K.

### D-02: Same Tc for every crystal, "intrinsic" to the fully reduced phase

**Claim (verbatim).** "every superconducting crystal displays the same transition temperature, Tc ≃ 18 K, indicating that Tc is an intrinsic property of the fully reduced phase rather than a parameter sensitive to processing details." (p. 4)

**Internal evidence.** In Fig. 3c and SM8 the diamagnetic onset lies near 17-19 K for all crystals that show shielding, while the shielding fraction at low T varies from about -0.05 to -0.70. The specific heat of the same material (Fig. 3f, SM p. 19) shows Tc components at 15.9 K (σ 2.4 K) and 10.8 K, so superconducting regions with lower Tc exist inside crystals that all share the same magnetic onset; the paper attributes this to local oxygen content, which means Tc depends on oxygen content. "Fully reduced" is not shown (C-03).

**Literature.** An independent study finds an onset near 18 K for the n = 5 analogue after reduction at 310-320 °C and loss of superconductivity at 330 °C [C-001]: onset temperature stable, fraction sensitive.

**Alternatives.** A constant onset with a widely varying volume fraction (5%-70%) is also what a minority superconducting phase of fixed composition would give, whatever the rest of the crystal is; the crystals are not shown to be single-valued in oxygen content.

**Standard practice.** To call Tc intrinsic, show Tc against measured oxygen content or against a controlled variable, not only against reduction time (P-8, P-22).

**Strongest reading.** The onset of diamagnetism is reproducible at about 17-19 K across crystals and routes; its independence of oxygen content is not tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, SM8, Fig. 3f; C-001
- **Would settle it:** Tc against measured oxygen content on single crystals.
- **Summary:** The onset is reproducible; that Tc is intrinsic to a fully reduced phase is untested.

### D-03: Hysteresis loop and Hc1 ≈ 1060 Oe

**Claim (verbatim).** "Field-dependent magnetization at 2 K shows a clear hysteresis loop (Fig. 3a), from which we estimate a lower critical field of Hc1 ≈ 1060 Oe, close to the value reported for La6Ni5O12" (p. 4)

**Internal evidence.** The loop in Fig. 3a is clearly open, with extrema near ±10.5 emu/cm3 at about ±1.3-1.4 kOe, which shows irreversible (pinned) flux. The method for Hc1 is not described. The virgin branch (read from the panel, ±0.3 emu/cm3, ±0.1 kOe) starts at +1.5 emu/cm3 at zero field and reaches a minimum of about -3.3 emu/cm3 near 0.7-0.9 kOe, so a flux-entry field near 1 kOe is possible. But complete shielding would give M = -H/4π(1-N) = -64 emu/cm3 at 800 Oe for N = 0; the observed minimum is about 5% of that, and Fig. 3b shows shielding already down to -0.36 at 100 Oe and -0.15 at 1 kOe. A uniform bulk superconductor with Hc1 ≈ 1 kOe should shield roughly independently of field up to about Hc1(1-N), so flux enters much of the sample well below the stated Hc1. Whether Fig. 3a is the same crystal and normalization as Fig. 3b is not stated.

**Literature.** The independent n = 5 study gives Hc1 ≈ 950 Oe from "the initial low-field response" [C-001], so "close to" holds.

**Alternatives.** Weak links, small superconducting regions or an uncorrected demagnetization factor would lower the low-field response.

**Standard practice.** State how Hc1 is extracted (deviation from linear virgin M(H)) and correct for N (P-24, P-25).

**Strongest reading.** The crystal shows a pinned, type-II hysteresis loop at 2 K; the quoted Hc1 has no stated method and does not match the low-field shielding of Fig. 3b.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b; C-001
- **Would settle it:** state the Hc1 criterion and plot ZFC M(H) at low field for the crystal of Fig. 3b.
- **Summary:** The hysteresis is clear; Hc1 has no stated method and is out of scale with Fig. 3b.

### D-04: Shielding fraction above 60%

**Claim (verbatim).** "In the optimally reduced samples, the superconducting volume fraction exceeds 60%, as estimated from the zero-field-cooled (ZFC) shielding signal (Fig. 3b) at 10 Oe." (p. 4)

**Internal evidence.** Fig. 3b (read ±0.03) gives 4πM/H at 2-3 K of -0.87 (10 Oe, one curve with scatter ±0.05), -0.57 (50 Oe), -0.36 (100 Oe), -0.33 (500 Oe), -0.15 (1000 Oe). The quoted ">60%" therefore holds only at the lowest field, for one curve of the best crystal, and the fraction falls by half between 10 and 50 Oe, far below the quoted Hc1. Fig. 3c and SM8a give -0.55 to -0.63 at 50 Oe for three crystals and -0.70 for one indirect-reduction crystal; other crystals in the same batches give -0.05 to -0.11. Three corrections are missing. (1) Demagnetization: 4πM/H is plotted uncorrected, and the text expects "-1" for perfect diamagnetism; the Supplement equates a raw -0.6 with "a reproducible shielding fraction of 60%" (SM p. 11). For a cuboid of 200 × 200 × 100-200 µm3 in an in-plane field, Eq. 22 of [C-010], N ≈ 4ab/[4ab + 3c(a+b)] with c the edge along the field, gives N = 0.31-0.40 (that paper states ΔN < 0.05 for cuboids), so perfect shielding would read -1.45 to -1.67 and f = |4πM/H|(1-N): 0.87 gives 0.52-0.60 (0.48-0.64 with ΔN = 0.05) and 0.65 gives 0.39-0.45. (2) Volume: the stated dimensions imply 0.028-0.056 mg, not the 0.01-0.02 mg stated (D-07). The two descriptions of the crystals cannot both hold, and they give different answers. If the weighed masses of the best crystals (0.009-0.012 mg, SM8) are right and the crystals are the 200 µm platelets of the Fig. 3a caption, the thickness is 32-43 µm and N = 0.16-0.19, so 0.87 gives about 0.70-0.73 (0.66-0.78 with ΔN = 0.05). If the stated dimensions are right and the moment was normalized with the weighed mass, the plotted 4πM/H is too large by about 2.8 and the fraction would be about 0.2. The paper does not say which normalization was used. (3) ZFC shielding measures connected superconducting paths, so a superconducting shell or a connected minority network can shield fully with a small volume; it is an upper bound on volume fraction, not the fraction. Fig. 3b is described as ZFC and FC, but no field-cooled curve can be identified, so no Meissner fraction is given.

**Literature.** The independent n = 5 study reports 26% shielding at 100 Oe on seven crystals with total mass 0.287 mg [C-001]; the trilayer study reports about 2% [C-002]. Both quote shielding with the same caveats; this paper's values are higher but not corrected as in P-24.

**Alternatives.** Filamentary or surface superconductivity is excluded as the main origin only if the volume fraction is independently known: specific heat gives about 56% on crystals of unspecified number and mass (E-02).

**Standard practice.** Shielding is quoted as a volume fraction only after a demagnetization correction from the actual geometry, with the volume uncertainty, the field dependence, and FC data (P-24, P-25, P-10). A cuboid's effective demagnetizing factor must be computed for its shape [C-010].

**Strongest reading.** The best crystals shield 55-70% of the applied field at 10-50 Oe in raw 4πM/H (-0.87 at 10 Oe for one curve). After a demagnetization correction this is about 50-60% at 10 Oe for the stated dimensions and about 70% for platelets of the weighed mass, and about 33-52% at 50 Oe; it falls to about 22-30% at 100 Oe and is an upper bound on the superconducting volume fraction. ">60%" is neither reached nor excluded: it depends on which description of the crystal size holds and on a correction the paper does not make.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c, p. 4 (crystal dimensions), SM8; C-010
- **Would settle it:** ZFC and FC curves from 1 Oe with the effective N computed from the measured crystal geometry, the mass or volume with its uncertainty, for the crystals used.
- **Summary:** Raw 4πM/H reaches -0.87 at 10 Oe only; with demagnetization and volume unresolved, >60% is neither shown nor excluded.

### D-05: Background subtraction with over-reduced crystals

**Check.** The over-reduced crystals give 4πM/H ≈ 0 to -0.002 (Fig. 3c green, SM8c), so the ferromagnetic Ni and diamagnetic backgrounds are small compared with the -0.1 to -0.9 superconducting signals, and the subtraction does not drive the result. It uses different crystals of different mass.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The background curves are near zero, so the subtraction does not change the signal.

### D-06: Demagnetization factor "minimal"

**Claim (verbatim).** "because the crystals were measured with the field in the plane of the platelets, the associated demagnetization factor is minimal" (p. 4)

**Internal evidence.** The crystals are "typically 200×200×100-200 µm3" (p. 4), a cuboid with thickness one half to one times the lateral size; the Fig. 3a caption calls them "platelets of approximately 200 µm" and says this "leads to a small demagnetization factor". No factor is stated and none is applied to Fig. 3b,c or SM8; the text expects 4πM/H = -1 for perfect diamagnetism. Prozorov and Kogan give, for a rectangular cuboid, N ≈ 4ab/[4ab + 3c(a+b)] (their Eq. 22, stated there to be accurate to ΔN < 0.05), c being the edge along the field [C-010]. With the field along a 200 µm edge and the other edges 200 µm and 100-200 µm this gives N = 0.31-0.40 (a calculation from the paper's dimensions). Perfect shielding would then read -1.45 to -1.67, not -1. The weighed masses of the best crystals (0.009-0.012 mg, SM8) imply thinner platelets, 32-43 µm at 200 µm lateral size (D-07), for which the same formula gives N = 0.16-0.19 and perfect shielding would read about -1.2.

**Literature.** C-010 supports the need to compute N for cuboids; the number for these dimensions is my calculation from its formula.

**Alternatives.** The statement holds better for the thin platelets that the weighed masses imply (N ≈ 0.17) than for the stated dimensions (N ≈ 0.31-0.40); the paper says "typically" and "platelets".

**Standard practice.** State N, or at least a bounded range, and apply it before quoting a volume fraction (P-24).

**Strongest reading.** The demagnetization correction is of order 17-40% depending on the crystal thickness and is not applied; "minimal" is asserted without a number.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4 (dimensions), Fig. 3a caption and inset, SM8; C-010
- **Would settle it:** the effective demagnetizing factor computed from the measured crystal geometry and applied to the data.
- **Summary:** N ≈ 0.17-0.40 by a published cuboid formula, depending on thickness; "minimal" is asserted and no correction is applied.
- **Verification note:** severity lowered from Major in Phase 7; the Fig. 3a caption (platelets, small demagnetization factor) and the weighed masses of SM8 (p. 15) give N ≈ 0.17, so the correction does not remove the shielding; the effect on the quoted fraction is carried by D-04. See 07_verification.md.

### D-07: Crystal mass from the stated dimensions

**Claim (verbatim).** "typically 200×200×100–200 µm3 (Supplementary Information), corresponding to a mass of roughly 0.01-0.02 mg (ρ =7.04 g cm−3) per crystal." (p. 4)

**Internal evidence.** 200 × 200 × 100 µm3 = 4 × 10^-6 cm3; times 7.04 g cm-3 gives 0.028 mg. 200 × 200 × 200 µm3 = 8 × 10^-6 cm3 gives 0.056 mg. The stated mass is 2.8 times too small for the stated dimensions when the ends of the two ranges are paired (0.01 against 0.028, 0.02 against 0.056 mg), and 1.4-5.6 times for other pairings. The density itself is right: Table 1 gives a cell volume of 513.8 Å3 and Z = 2, so ρ = 7.04 g cm-3. SM8 legends list masses of 0.009-0.041 mg for the crystals, and the "Supplementary Information" does not list dimensions. A mass near 0.01 mg also needs a balance with about 1 µg resolution, and the weighing method is not described. It is not stated whether 4πM/H uses the weighed mass or the dimensional volume.

**Literature.** Not applicable.

**Alternatives.** The dimensions may be loose upper values; typical crystals could be about 120 × 120 × 100 µm3.

**Standard practice.** State how the volume used in 4πM/H was obtained and with what uncertainty (P-3, P-5).

**Strongest reading.** The stated mass and the stated dimensions disagree by a factor of about 2.8 (1.4-5.6 for other pairings of the ranges). The weighed masses of SM8 (0.009-0.041 mg, 0.009-0.012 mg for the best crystals) show that masses were recorded, but not whether they or the dimensions normalize the shielding.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, Table 1, SM8
- **Would settle it:** the measured dimensions and mass of each crystal in SM8 and how volume was obtained for 4πM/H.
- **Summary:** The stated dimensions give 0.028-0.056 mg, not 0.01-0.02 mg; the weighed masses are in SM8, so the effect on the fractions is carried by D-04.
- **Verification note:** severity lowered from Major in Phase 7; SM8 (p. 15) lists the weighed mass of every plotted crystal and p. 4 says "typically" and "roughly", so a corrected sentence cures it. See 07_verification.md.

### D-08: "All" 0.01 mg crystals show about -0.65

**Claim (verbatim).** "all crystals of approximately 0.01 mg show a consistent ZFC shielding signal at 2 K of about −0.65 (where -1 is expected for perfect diamagnetism)" (pp. 4-5)

**Internal evidence.** In SM8a (50 Oe, direct 100 h) three curves match legend entries of 0.010-0.012 mg and give -0.55, -0.57 and -0.63 (read ±0.03): mean about -0.58, below the quoted -0.65. A 0.041 mg crystal gives -0.32. Three further curves at about -0.11, -0.10 and -0.05 carry no legend entry, so their masses are unknown. SM8 says "> 4 samples for each type", and the caption says "selected crystals", so what is shown is a subset. Fig. 3c shows -0.56 at 3 K for the direct 100 h curve. The "-1 expected" ignores demagnetization (D-06).

**Literature.** Not applicable.

**Alternatives.** The unlabelled curves may be larger or non-optimal crystals.

**Standard practice.** Show all measured crystals with their masses and state the selection rule (P-7, P-22).

**Strongest reading.** Three crystals of about 0.01 mg give -0.55 to -0.63 at 50 Oe; other crystals from the same batch give -0.05 to -0.11.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM8a, Fig. 3c
- **Would settle it:** the masses and shielding of every crystal measured, in one table.
- **Summary:** Three 0.01 mg crystals give -0.55 to -0.63; unlabelled crystals in the same panel are far weaker.

### D-09: Reduction conditions limit the superconducting fraction

**Claim (verbatim).** "The reduction step and possibly air sensitivity appear to be the principal factor currently limiting the superconducting fraction: superconductivity is optimized only within a narrow window of reduction time, depends on sample mass through diffusion-limited kinetics, and is most spatially homogeneous when crystals are in direct physical contact with the reducing agent." (Discussion p. 6)

**Internal evidence.** Shielding drops from -0.56 (100 h) to -0.19 (130 h) in Fig. 3c/SM8b (different fields, 50 and 100 Oe), crystals of 0.041 mg show -0.32 against -0.55 to -0.63 at 0.011 mg (SM8a), and over-reduced crystals show none. "Narrow window" rests on two durations at one temperature (300 °C). Spatial homogeneity is not measured, and the highest fraction in the paper (-0.70) is an indirect-contact crystal (SM8d; SM p. 15: "some crystals with the largest volume fraction as the method is softer"). Air sensitivity is not tested.

**Literature.** The independent n = 5 study also finds a narrow reduction window, in temperature (310-330 °C) [C-001], which is consistent with the qualitative statement.

**Alternatives.** Crystal-to-crystal differences in thickness, cracks or oxygen content from the HPHT growth, independent of the reduction.

**Standard practice.** A window needs several values of the variable; a diffusion argument needs a size series with fixed time.

**Strongest reading.** Longer reduction (130 h) and larger crystals show lower shielding, and over-reduction destroys it; the width of the window, the homogeneity ranking and air sensitivity are not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, SM8; C-001
- **Would settle it:** a time series at fixed temperature on crystals of matched size, with oxygen content measured.
- **Summary:** Duration and size trends are shown; window width, homogeneity and air sensitivity are not.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04 (G-01, G-03), D-06 and D-07 (D-04, D-08)
- Registry changes made in this phase: none
