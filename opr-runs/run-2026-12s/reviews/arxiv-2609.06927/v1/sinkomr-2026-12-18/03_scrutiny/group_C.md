# Group C: Comparison with momentum-direct interlayer excitons

Readings from Fig. 2d at 12.5 µW (400 dpi crop, ±15% on each height): MoSe2/PEA IX ≈ 2.0k counts at 1.47 eV, FWHM ≈ 120 meV; WSe2/MoSe2 IX ≈ 0.50k (plotted ×6) → ≈ 83 counts at 1.37 eV, FWHM ≈ 70 meV (the ≈ 45 meV of Fig. 3e is the 80 K value of another series); trilayer main peak ≈ 1.05k (×3) → ≈ 350 counts at 1.40 eV and a shoulder near 1.47 eV ≈ 0.43k (×3) → ≈ 145 counts. Peak-count ratio of the two bilayer IX bands: 2000 / 80 ≈ 25. Area ratio, using the widths of the plotted bands (120 and 70 meV): 25 × 120 / 70 ≈ 40; direct integration of the vector curves gives ≈ 265 and ≈ 6.5 count·eV, again ≈ 40 (range 30 to 55, mainly from the baseline of the ×6 trace). Fig. 2e at 12.5 µW gives ≈ 250, i.e. the plotted "effective radiative efficiency ratio" is about 6 times (4.5 to 8) the area ratio of the raw bilayer spectra.

### C-01: The WSe2/MoSe2 reference is momentum-direct

**Claim (verbatim).** "allows us to simultaneously observe the momentum-indirect IX emission in the MoSe2/PEA heterostructure (denoted as IXT/P) and the momentum-direct IX emission in the WSe2/MoSe2 heterostructure" (p. 4, Fig. 2d)

**Internal evidence.** The WSe2 was stacked "with precise long-edge alignment with MoSe2". No SHG, polarization-resolved Raman or other determination of the crystal axes or the twist angle is reported; long edges of exfoliated flakes can be zigzag or armchair, so edge alignment does not distinguish 0°, 60° and 30°. The 1.37 eV IX peak and its narrow width (≈ 45 meV at 80 K in Fig. 3e; ≈ 70 meV in the 12.5 µW spectrum of Fig. 2d) are consistent with the IX of aligned MoSe2/WSe2 as cited ([24], [25]; not opened), and its intensity relative to the intralayer lines in this region is in the range expected of an aligned stack, but no angle is stated.

**Literature.** [24] and [25] are cited for the IX energy; not opened.

**Alternatives.** A twist away from 0° or 60° by more than a few degrees makes the IX momentum-indirect in the TMD/TMD case too, so a misaligned reference would underestimate IX_T/T and inflate the ratio of C-04.

**Standard practice.** Angle determination by SHG or polarization Raman on both flakes, and a statement of the accuracy (P-6, P-12); not given.

**Strongest reading.** The WSe2/MoSe2 region shows a typical aligned-stack IX peak; its alignment and thus its "momentum-direct" character rest on edge alignment alone.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, Fig. 3e
- **Would settle it:** SHG on both flakes giving the twist angle with its uncertainty.
- **Summary:** The reference's alignment is inferred from edge alignment; no angle was measured.

### C-02: IX_T/P is much stronger than IX_T/T

**Claim (verbatim).** "the PL intensity of the momentum-indirect IXT/P is significantly stronger than that of the momentum-direct IXT/T" (p. 4, Fig. 2d)

**Check.** Comparing the two bilayer regions at the same power (12.5 µW): peak counts ≈ 25 times higher, integrated PL about 40 times higher (range 30 to 55), as above. Within the trilayer region itself the plotted IX_T/T peak (≈ 350 counts) is higher than the IX_T/P shoulder (≈ 145 counts), so the statement holds across regions, not within the trilayer. Adding PEA beneath MoSe2 raises the 1.4 eV IX_T/T intensity by a factor ≈ 4 (350 against 83 counts) and shifts it by ≈ +30 meV (1.37 to 1.40 eV); the IX_T/T of the trilayer is therefore not the IX_T/T of the WSe2/MoSe2 bilayer (see C-03, C-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The MoSe2/PEA IX is ≈ 25× (peak) to ≈ 40× (area) stronger than that of WSe2/MoSe2 at 12.5 µW; not so inside the trilayer.

### C-03: Effective radiative efficiency ratio of about 300

**Claim (verbatim).** "the effective radiative efficiency ratio of IXT/P to IXT/T reaches a maximum of approximately 300" (p. 5, Fig. 2e)

**Internal evidence.** Fig. 2e: ≈ 285 (±15) at 1 to 5 µW falling to ≈ 115 (±10) at 140 µW; a second device gives ≈ 160 (text, Fig. S10). The definition and the correction for "the reduced absorption of MoSe2 due to the top monolayer WSe2 and the competing charge transfer from MoSe2 to PEA and WSe2" are in Note 3 (not supplied). From the main text alone the plotted ratio is about 6 (4.5 to 8) times the raw bilayer area ratio and about 700 times the raw within-trilayer ratio (145 / 350 ≈ 0.4; 300 / 0.4 ≈ 700), so it depends wholly on the modelled correction. The comparison is also changed by the PEA layer's effect on the T/T emission (C-02). No uncertainty is given. The factor between raw and corrected values here (≈ 6) differs from that in B-04 (≈ 3); the two corrections need not share an origin, and Note 3 would say.

**Literature.** None.

**Alternatives.** An efficiency ratio built on an assumed charge-transfer branching ratio inherits that assumption; the TA kinetics (Fig. 1g: 0.33 ps for MoSe2 → PEA) are the only branching information given and none for WSe2 hole transfer.

**Standard practice.** A ratio defined from measured quantities, with an uncertainty from the correction (P-3, P-4, P-9, P-16); not shown.

**Strongest reading.** Two bilayer regions differ by about 40 times in integrated IX emission at 12.5 µW; the "effective efficiency ratio" is a model output that cannot be examined.

**Severity (Phase 7 defence pass).** The authors can reply that the headline "two orders of magnitude" does not rest on this ratio: p. 5 states "an enhancement of approximately two orders of magnitude compared to IXs in WSe2/MoSe2 (~0.5%)" from the 34-device PLQY statistics (Fig. 2f). The unseen model therefore removes a supporting number, not a conclusion; the narrowing of the headline is in C-04. Lowered from Major to Minor.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, 2e; Supp. Note 3 not supplied
- **Would settle it:** Supplementary Note 3 with the model, its inputs (absorption, hole-transfer branching) and their uncertainties; and measured IX_T/T lifetimes in both regions.
- **Summary:** The ratio is a modelled correction (Note 3, missing) of raw spectra that differ by about 40 (bilayers) or 0.4 (inside the trilayer).

### C-04: Two orders of magnitude over momentum-direct IXs in TMD/TMD

**Claim (verbatim).** "the radiative recombination efficiency of this momentum-indirect IX exceeds that of momentum-direct IXs in monolayer TMD/TMD heterostructures by two orders of magnitude" (Abstract; p. 4 to 5, Fig. 2e, f)

**Internal evidence.** Three results bear on it: the bilayer-to-bilayer integrated PL ratio ≈ 40 (30 to 55) at 12.5 µW (C-02); the modelled ratio 115 to 285 across 1 to 140 µW and 160 in a second device (C-03); and the PLQY means 35.2% and 0.5%, a ratio of 70 (1.85 orders) from 34 MoSe2/PEA devices and the nine of 27 WSe2/MoSe2 devices with detectable IX (B-08). They give 1.6 to 2.5 orders; the paper itself states the PLQY result as "an enhancement of approximately two orders of magnitude" (p. 5). The comparison is made against WSe2/MoSe2 stacks that the paper does not describe as hBN-encapsulated or annealed (nothing in the Methods or the results says so; the Introduction, p. 2, names these steps as the usual requirements for visible IX), and 18 of 27 showed no IX at all. The quantity called "radiative recombination efficiency" is measured as PL intensity or PLQY, which depend on non-radiative loss, absorption and charge-transfer yield as well as on the radiative rate. The rates cannot be separated from the main text because the IX_T/T lifetime is not given. From k_r = η / τ, with η = 0.352 and τ = 43 ns, k_r(P) ≈ 8 × 10⁶ s⁻¹; the ratio of radiative rates is 70 × τ_T / 43 ns, which is ≈ 3 for τ_T = 1.8 ns (the lifetime reported in [6], C-009) and ≈ 65 for τ_T = 40 ns: the "two orders" in rate is reached only for T/T lifetimes of tens of ns. This is an order-of-magnitude figure: 43 ns is the longer of two decay components (4.2 and 43 ns, amplitudes not stated, Fig. 1e) and η is a mean over 34 devices while τ comes from one.

**Literature.** [6] (C-009) reports ~1.8 ns for MoSe2–WSe2 IX; later work reports longer times, not opened. No cited work gives a PLQY for IX in hBN-encapsulated, annealed, aligned stacks.

**Alternatives.** (i) A better-made T/T reference (hBN encapsulation, annealing, measured alignment) might raise its PLQY and lower the ratio; whether it would is not known from the sources opened; (ii) the ratio is partly a ratio of non-radiative losses; (iii) PEA changes the optical and dielectric environment of MoSe2 (C-02).

**Standard practice.** A comparison to the best reference and a rate decomposition using both lifetimes and PLQY (P-6, P-7, P-11, P-23); lifetimes of the reference are not given.

**Strongest reading.** As-fabricated, unencapsulated MoSe2/PEA heterostructures emit IX light about 40 times more (same-device integrated counts at 12.5 µW) to 70 times more efficiently (mean PLQY) than comparable unannealed WSe2/MoSe2 stacks; this is not shown to be a property of the radiative recombination rate or to hold against optimized TMD/TMD heterostructures.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, 2e, 2f; p. 2; C-009
- **Would settle it:** TRPL and PLQY of IX in the WSe2/MoSe2 reference (and in hBN-encapsulated, annealed, SHG-aligned stacks), to give both radiative rates.
- **Summary:** About two orders in PL efficiency hold for these devices; radiative rate and the general TMD/TMD comparison are not shown.

### C-05: Power dependence in the three regions

**Check.** The text says the peaks in all three regions show a blueshift and sublinear power increase (Fig. S8, not supplied), with no exponents given in the main text. The claim cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. S8 not supplied
- **Would settle it:** Fig. S8 with fitted exponents.
- **Summary:** The evidence is only in the missing supplement.

### C-06: Strong IX emission in the WSe2/MoSe2 region

**Check.** Fig. 2d (WSe2/MoSe2, ×6): IX peak ≈ 500 at 1.37 eV, intralayer features ≈ 470 (1.61 eV), ≈ 400 (1.65 eV), ≈ 240 (1.73 eV) in plotted units. The IX peak is the highest in this region and, with a width of about 70 meV in this spectrum against 20 to 30 meV, carries about 2 to 3 times the area of any one intralayer feature. "Dominates" is mild; "strong" is relative to the intralayer lines of the same region, not to other devices (the same device's IX is the weakest of the three regions). "Favorable momentum alignment" is inferred; see C-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The IX peak is the largest feature in the WSe2/MoSe2 region of Fig. 2d, as worded.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04
- Registry changes made in this phase: none
