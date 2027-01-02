# Group B: Magnetism

### B-01: Butterfly magnetoresistance indicates magnetic ordering

**Claim (verbatim).** "displays a butterfly-shaped hysteresis (Fig. 2a), which is indicative of magnetic ordering within the 2DEG" (p. 2, Fig. 2a)

**Internal evidence.** Fig. 2a shows a hysteretic MR of about 0.06 %; neither thickness nor temperature is given. Fig. S9a shows similar loops at 1.7-2.3 K.

**Alternatives.** Sweep-rate or thermal artefacts, or field history of the magnet; no sweep-rate test is shown.

**Strongest reading.** Some field-history dependence exists in the in-plane MR.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; paper: Fig. S9a
- **Would settle it:** Sweep-rate dependence and stated sample and temperature.
- **Summary:** Hysteretic MR is shown, but sample and temperature of Fig. 2a are not stated and sweep-rate effects are not tested.

### B-02: Square anomalous Hall loop

**Claim (verbatim).** "The resulting anomalous Hall resistivity (ρAHE ) exhibits a pronounced square hysteresis loop with a coercivity of ∼ 0.02 T" (p. 2, Fig. 2b)

**Internal evidence.** Fig. 2b gives ρAHE ≈ 145 µΩ cm at 2.2 nm, i.e. 145e-8 Ω m / 2.2 nm ≈ 660 Ω. Fig. S3 gives 117 µΩ cm at 2.48 nm (≈ 470 Ω), while Fig. S10 gives Rs ≈ 280 Ω/sq at 2.5 nm (ρxx ≈ 70 µΩ cm): the implied Hall angle is ≈ 1.7 if that film stands for the 2.48 nm one. Rs of the 2.2 and 2.48 nm films is not given; even with the ≈ 1000 Ω/sq of the 1.8 and 3 nm films it would be ≈ 0.5-0.7, still implausibly large. The processing example (Fig. S2, 2.8 nm) has a ±4 Ω loop, about 1 µΩ cm, against 117 (2.48 nm) and 10 (3 nm) µΩ cm in Fig. S3. Its raw trace (S2a) is offset by about 180 Ω, its 'antisymmetrized' trace (S2b) is not odd in field, and its coercive fields are about -0.08 and +0.03 T, not 0.02 T. The formula given in the caption does not fix which sweeps are combined.

**Alternatives.** Admixture of Rxx into Rxy, or a unit or thickness error in the conversion to resistivity. Neither is excluded.

**Standard practice.** Raw and processed traces for the 2.2 nm sample and the conversion used are needed (P-5, P-8, P-12).

**Strongest reading.** A switching, hysteretic component appears in the Hall signal at low temperature; its magnitude is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; paper: Fig. S2; paper: Fig. S10
- **Would settle it:** Raw Rxy and Rxx loops for both sweep directions for 2.2 and 2.48 nm, with the conversion to ρ.
- **Summary:** Hysteretic loops are shown, but their size conflicts with the sheet resistance and with the processing example, and the raw loop is not shown for that sample.

### B-03: ρAHE falls rapidly with thickness

**Claim (verbatim).** "the magnitude of ρAHE is largest for the thinnest LTO layer thicknesses (tLT O ) and decreases rapidly with increasing (tLT O )" (p. 2, Fig. S3)

**Internal evidence.** Fig. 4c reads 145, 117, 10, 29, 68, 18, 35, 17, 5 µΩ cm from 2.2 to 9 nm: 3 nm is below 4, 4.12, 5, 7 and 7.45 nm.

**Strongest reading.** ρAHE is largest at 2.2 and 2.48 nm and small but variable above.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c; paper: Fig. S3
- **Would settle it:** Repeat films at several thicknesses.
- **Summary:** The two thinnest films are largest, but the trend is not monotonic.

### B-04: Square low-field magnetization component is interfacial and vanishes above 20 K

**Claim (verbatim).** "Consistent with the AHE results, this feature is fragile and disappears above 20 K" (p. 3, Fig. 2c,d)

**Internal evidence.** Fig. S4 shows a central narrowing with a shoulder near ±1 µemu at zero field in all eleven loops from 2 to 80 K. Fig. 2d's arrows point to it at 50 and 80 K, where the caption says the square contribution has disappeared. What changes below 15 K is a rise of the high-field value (≈ 4 to 8 µemu) with little added hysteresis. Fig. 2e samples M at 0.2 T, which measures that rise and not the square loop.

**Authors' best reply.** The step is flatter at 2-10 K than above, where it reads as a change of slope. But the zero-field remanence of the total stays near 1 µemu at all temperatures; a square ferromagnetic part lost above 20 K would lower it. A flatter background slope at low temperature can make the same step look sharper.

**Literature.** Garcia et al. document spurious hysteretic signals at this µemu level from handling and impurities [C-009].

**Alternatives.** The kink may be a temperature-independent contribution of substrate, holder or impurity; the low-temperature rise is what paramagnetic centres give.

**Standard practice.** Substrate-only measurements at the same temperatures are needed (P-3, P-10).

**Strongest reading.** The total moment rises below about 15 K, and a small hysteretic feature exists at all measured temperatures.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. S4; paper: Fig. 2d
- **Would settle it:** M(H) of an annealed bare substrate and of the film, subtracted, at 2-80 K.
- **Summary:** The central kink of about ±1 µemu appears at every temperature from 2 to 80 K.

### B-05: Matching coercive fields show the 2DEG orders

**Claim (verbatim).** "The close correspondence between the coercive fields of the low-temperature magnetic hysteresis loops and the anomalous Hall effect provides clear evidence that the interfacial 2DEG itself undergoes magnetic ordering" (p. 3)

**Internal evidence.** The AHE is from a 2.2 nm film and M(H) from a 2.5 nm film. The magnetometry kink persists to 80 K (B-04) while the Hall loop collapses by about 20-50 K, so the two do not share a temperature dependence. No coercive field is extracted for the kink separately from the broad loop.

**Alternatives.** Coincidence of two small coercivities; magnet remanence affects both instruments.

**Strongest reading.** Both measurements show hysteresis of a few hundredths of a tesla at 2 K.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. S4; paper: Fig. 2b; paper: Fig. 2c
- **Would settle it:** AHE and magnetization on the same film versus temperature, after substrate subtraction.
- **Summary:** The magnetization feature being matched is present above the Hall transition, on a different sample thickness.

### B-06: High-temperature magnetism comes from substrate oxygen vacancies

**Claim (verbatim).** "these results strongly suggest that the larger magnetic signal arises from the KTO substrate itself, likely associated with oxygen-vacancy-induced magnetism" (p. 3)

**Internal evidence.** The argument is by exclusion: little Ti XMCD, hence substrate. SQUID samples were measured as grown; no substrate is shown. The total is large: Fig. S5c saturates at ±35 µemu, about 3.5 µB per film formula unit on the Fig. 2c scale, so it cannot all be film Ti.

**Literature.** Ning et al. attribute vacancy ferromagnetism to the interface region, and show a diamagnetic bare-substrate control [C-003]. Garcia et al. list impurity and handling sources at these levels [C-009].

**Alternatives.** Ferromagnetic contamination, holder or backside contribution, interface vacancies.

**Standard practice.** P-3 and P-10 are not met.

**Strongest reading.** Most of the moment is unlikely to be from film Ti3+.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. 4 Methods; paper: Fig. S5c; C-003; C-009
- **Would settle it:** Substrate annealed through the same growth cycle, measured by SQUID.
- **Summary:** No bare or annealed substrate was measured, so the source of the large signal is not identified.

### B-07: XMCD shows only a very small Ti moment

**Claim (verbatim).** "The XMCD signal reveals only a very small magnetic moment associated with Ti ions" (p. 3, Fig. S5)

**Internal evidence.** Fig. S5b: features of 0.2-0.6 % on a nonzero baseline; the two field directions mirror each other only in places. The SI itself says a reliable moment is hard to extract (0.011 µB/Ti). No sum-rule details are given.

**Strongest reading.** Any Ti moment at 2 K and 6 T is small.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5b
- **Would settle it:** Field-reversal and polarization-reversal averages with error bars.
- **Summary:** The data bound the Ti moment to be small, but the noisy signals at ±6 T do not establish a finite one.

### B-08: In-plane easy axis is consistent with the interfacial ferromagnetism

**Claim (verbatim).** "reveal pronounced magnetic easy-axis anisotropy favoring the in-plane direction, consistent with the observed interfacial ferromagnetic ordering of the system" (p. 3, Fig. S5c)

**Internal evidence.** Fig. S5c compares total signals (no component separation, and the large one is attributed to the substrate). A square, fully remanent AHE loop for H out of plane indicates a perpendicular easy axis.

**Literature.** Ning et al. report in-plane vacancy ferromagnetism at KTaO3 interfaces [C-003].

**Alternatives.** The anisotropy is that of the unidentified large component.

**Strongest reading.** The total magnetization saturates more easily in plane.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S5c; paper: Fig. 2b
- **Would settle it:** Component-separated in-plane and out-of-plane loops of the same film.
- **Summary:** The in-plane easy axis belongs to the large total signal and sits uneasily with a square out-of-plane Hall loop.

### B-09: Ferromagnetism emerges intrinsically within the 2DEG

**Claim (verbatim).** "establishing that ferromagnetism emerges intrinsically within the 2DEGs" (Introduction, p. 2)

**Internal evidence.** The magnetometry support fails (B-04, B-05). What remains is AHE and butterfly MR in the conducting layer.

**Literature.** Al-Tawhid et al. find an anomalous Hall signal from oxygen vacancies in reduced KTaO3, with paramagnetic (non-hysteretic) behaviour [C-005].

**Alternatives.** Vacancy or impurity moments at the interface polarizing the carriers.

**Strongest reading.** The conducting layer of the thinnest films shows hysteretic magnetotransport consistent with magnetic order.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; paper: Fig. S4; C-005
- **Would settle it:** Gate or annealing dependence of the AHE, and a probe of interface moments (Ta and Ti XMCD).
- **Summary:** Hysteretic Hall and MR signals point to magnetism felt by the carriers; an intrinsic 2DEG origin separated from defects is not shown.

## Group B summary

- Verdicts: 0 Supported, 5 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
