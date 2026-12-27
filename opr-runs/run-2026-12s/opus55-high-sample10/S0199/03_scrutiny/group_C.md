# Group C: STEM-EDS and site assignment

Passages re-read: pp. 6–8, 13; Fig. 2 (embedded 200 ppi image, line-profile panels enlarged 2×); Fig. S1; Tables S2, S4.

Geometry used below (calculation from Table S2, x = 10 %, c = 23.865 Å): along c, Sb2 sits at z = 0, the two Mn2 atoms of a "PH" group at z = ±0.0204, i.e. ±0.49 Å from Sb2 and 0.97 Å from each other, and the Mn3 kagome layers at z = ±0.109, i.e. ±2.6 Å, about 2.1 Å from the nearer Mn2. Mn1 lies in the K layer at z = 1/4.

### C-01: HAADF matches the cell

**Check.** Fig. 2d and Fig. S1 show the expected layer periodicity, with K columns spaced ≈1.2 nm (≈c/2). No quantitative comparison is made, but for confirming a known cell this is enough.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** HAADF images show the layer sequence and c/2 periodicity of the refined cell.

### C-02: Cr double peaks at the kagome positions

**Claim (verbatim).** "Clearly, the periodic double peaks of Mn3 Kagome sites can be found corresponding to the repeated double peaks of Cr at the same position for both areas." (p. 7)

**Internal evidence.** In Fig. 2a (enlarged, reading ±0.3 at.%) the Cr trace runs between ≈1.3 and ≈2.6 at.% in both areas, with wiggles of 0.3–0.6 points that are about as large as its point-to-point fluctuation. No error band or noise estimate is given (P-3, P-9). In area 1 some maxima fall near teal lines; area 2 is flatter. Double peaks matching the Mn kagome pairs are not visible. The Cr maps (Fig. 2d, S1) show speckle without the lattice periodicity of the K, Mn and Sb maps.

(Calculation.) A random Cr distribution would make the Cr trace follow the Mn trace scaled by Cr/Mn: Mn varies ≈22–31 at.% (±≈17 %), so random Cr near 2 at.% would vary by ±0.3–0.4 points, peaking at the kagome positions too. Full Mn3 selectivity would remove Cr from the Mn2 and Mn1/K layers and modulate it more strongly than Mn. The observed modulation (±≈25 %) is no stronger than Mn's, so the trace does not separate the two cases.

**Literature.** Quantitative atomic-resolution EDS needs treatment of channelling and cross-talk ([C-008], record only; unverified judgement).

**Alternatives.** Noise; background errors that track total X-ray yield; Cr Kβ/Mn Kα overlap; a random distribution. None is excluded.

**Standard practice.** Error bands, Cr/(Cr+Mn) profiles compared with simulated random and selective models, more than one composition (P-12, P-19, P-25).

**Strongest reading.** At x = 10 % the Cr signal is present across the lattice at ≈2 at.% with weak modulation, some of it near kagome positions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, d; Fig. S1
- **Would settle it:** Cr/(Cr+Mn) line profiles with counting-error bands, compared with simulated profiles for random and Mn3-only Cr.
- **Summary:** The Cr trace (≈2 at.%) shows modulations no larger than noise or than a random distribution would give; double peaks are not visible.

### C-03: No Cr on Mn2

**Claim (verbatim).** "no obvious peaks of Cr3+ can be observed in Figure 2a at the Mn2 puckered honeycomb positions marked by the purple dashed vertical lines in either area, indicating no/minor amount of Cr3+ on the Mn2 site." (p. 7)

**Internal evidence.** The trace indeed has no distinct peaks at the PH lines, but it has no distinct peaks anywhere (C-02). Absence of a peak in a trace whose modulation is at noise level does not bound the Cr fraction on Mn2. Under a random distribution, Mn2 holds 2/9 of the Mn sites and would contribute a Cr peak of only ≈0.3 points above the K-layer minimum, which this trace could not show.

**Literature.** As C-02.

**Alternatives.** Random distribution; insufficient counts.

**Standard practice.** As C-02; an upper bound on Cr at Mn2 from the counting statistics.

**Strongest reading.** No Cr enrichment at Mn2 is seen; the data cannot exclude a random share of Cr there.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Would settle it:** An upper bound on Cr at the Mn2 positions from counting statistics, set against the random-distribution expectation.
- **Summary:** No Cr peak is seen at Mn2, but none is resolved anywhere, so absence at Mn2 sets no useful bound.

### C-04: Mn peak at Sb2 from EDS

**Claim (verbatim).** "a peak in the atomic fraction of Mn can be seen at the corresponding position in groups 1a, 1c, 1d, 2c and 2d, suggesting Mn3+/Sb3+ disorder on the Sb2 site." (p. 8)

**Internal evidence.** Sb2 lies 0.49 Å from each of the two Mn2 atoms along the profile. Resolving a separate Mn maximum between two Mn columns 0.97 Å apart requires an EDS resolution well below 0.5 Å. The paper itself describes the Mn and Cr maps as broadened by "limited X-ray counting statistics … together with sample drifting" (pp. 6–7). In Fig. 2a the PH features span one to three sampling points. A small maximum between the Mn2 pair is what the Mn2 columns plus noise would give, and it appears in five of eight groups, chosen without a stated rule (P-21).

**Literature.** None needed: geometry.

**Alternatives.** Overlap of the two Mn2 columns; noise; drift.

**Standard practice.** A resolution estimate (e.g. from the K or Sb column widths) and simulated profiles (P-25).

**Strongest reading.** The EDS profiles are compatible with Mn on Sb2 but cannot resolve it; the evidence for Mn on Sb2 is the SCXRD model (B-05).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Table S2 (z of Mn2); pp. 6–7
- **Would settle it:** A measured EDS point-spread width, showing whether features 0.5 Å apart can be separated.
- **Summary:** The claimed Mn peak sits 0.49 Å from two Mn2 columns, below the resolution the paper's own broadened maps imply.

### C-05: Asymmetric Mn2 peaks show vacancies

**Claim (verbatim).** "only groups 1b, 1d and 2c exhibit similar atomic fraction, while other groups show “asymmetric” peak heights, suggesting different occupancies of Mn3+ in these groups, which is consistent with Mn3+ vacancies on the Mn2 site." (pp. 7–8)

**Internal evidence.** The two Mn2 positions of a group are 0.97 Å apart; their "peaks" are not separately resolved (C-04). With an average vacancy of ≈12 % (Table S4), the two Mn2 columns of a group would differ in signal only through column-to-column fluctuations of that vacancy fraction, a fraction of 12 % of a feature that itself is not separately resolved. The Mn trace already fluctuates by ≈1–2 points (in 28–31 at.%) between features that should be equivalent. No criterion for "asymmetric" is given.

**Literature.** None needed.

**Alternatives.** Noise, drift, scan distortion.

**Standard practice.** A statistical test of asymmetry against counting noise (P-20, P-25).

**Strongest reading.** The asymmetries are compatible with vacancies and with noise alike.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Table S4
- **Would settle it:** Peak-height ratios with counting uncertainties for each group.
- **Summary:** Peak asymmetries of the unresolved Mn2 pair are not shown to exceed noise, so they do not test vacancies.

### C-06: Pronounced Cr preference for the kagome sublattice (headline)

**Claim (verbatim).** "Cr3+ exhibits a pronounced preference for the Mn Kagome sublattice" (abstract)

**Internal evidence.** Two lines of evidence are offered: the x = 10 % STEM-EDS profiles and the SCXRD Mn3 deficit. The SCXRD deficit cannot locate Cr (ΔZ = 1, and the paper says so, p. 6) and exceeds what Cr could produce (B-02). The STEM-EDS trace does not resolve Cr maxima above noise or above the random-distribution expectation (C-02, C-03). Only one composition (x = 10 %) and two ≈4 nm areas of one lamella are examined; the other five compositions are assumed (Fig. 2c). Mn1 (triangular, in the K layer) is not examined at all: no Mn1 line is marked in Fig. 2a. The Cr content of the measured crystal is not known (A-05). "Pronounced" needs a reference point: under a random distribution, 6/9 = 67 % of Cr would already sit on Mn3, so a preference must be shown relative to that, quantitatively. The paper's own text is more cautious: "the STEM-EDS data cannot provide definitive conclusion that Cr3+ solely occupies the Mn3 Kagome site … it is plausible to suggest" (p. 7). The abstract states the preference without that qualification (P-13).

**Literature.** Crystal-field theory gives Cr3+ (d3) a strong preference for octahedral sites (Dunitz & Orgel [C-006], McClure [C-007]; record only, unverified), and Mn3 and Sb2 are the octahedral sites here. So Cr on Mn3 is the expected outcome, which makes the claim plausible (tier 2), but plausibility is not demonstration.

**Alternatives.** Random distribution over Mn sites; Cr on Mn1; Cr on Sb2 (indistinguishable from Mn by X-rays). None is excluded by a measurement.

**Standard practice.** A technique with Cr/Mn contrast: neutron diffraction, where Cr and Mn scatter with opposite sign (recalled, b ≈ +3.6 vs −3.7 fm, not checked in this run), resonant X-ray diffraction, or site-resolved EXAFS/XMCD; quantitative EDS with errors; several compositions (P-12, P-19, P-23, P-25).

**Strongest reading.** Cr is incorporated (A-04); at x = 10 % STEM-EDS shows no Cr concentration on Mn2 or Sb2 and is compatible with Cr on Mn3; crystal-field arguments make Mn3 the expected host. A pronounced preference, at any composition, is not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Table S4; p. 6; p. 7; Fig. 2c
- **Would settle it:** Neutron (or resonant X-ray) diffraction refinement of Cr/Mn occupancies on Mn1, Mn2, Mn3 and Sb2 for the series, with measured compositions.
- **Summary:** One noisy EDS profile at x = 10 % and an X-ray deficit that cannot see Cr are compatible with, but do not show, a pronounced preference.

### C-07: Evolving Mn vacancies (headline)

**Claim (verbatim).** "accompanied by the evolution of Mn vacancies … on neighboring sites." (abstract)

**Internal evidence.** SCXRD shows a Mn2 electron-density deficit of 7.1(6) % to 14.3(12) % that grows with nominal x (Tables S2/S4), against none reported for the parent [40]. The deficit is far larger than Cr could produce (Cr on Mn2 would lower the apparent occupancy by at most ≈4 %), so the paper's reading "missing Mn3+ ions" (p. 7) is the simplest one. Three things are missing. (i) The STEM-EDS asymmetry offered as further proof (p. 7) is unresolvable (C-05). (ii) No charge compensation is given for removing up to 0.29 Mn per f.u. (−0.86 e if Mn3+), and the stated valences already fail to balance (A-08). (iii) No measured Mn content is reported (A-05), which SEM-EDS would provide. X-rays alone cannot tell a vacancy from a light substituent on Mn2; the paper does not discuss that option.

**Literature.** [40] abstract [C-001] does not address Mn2 occupancy.

**Alternatives.** A light-element substituent on Mn2 (for example Al from the alumina crucible; reviewer's speculation, nothing in the paper tests it); systematic error in the refinement.

**Standard practice.** Composition analysis and a charge-compensation scheme for vacancies (P-24, P-30); a second technique (neutron diffraction) for the occupancy (P-12).

**Strongest reading.** SCXRD shows a Mn2 deficit of 7–14 % that increases with nominal Cr content in one crystal per composition; vacancies are the most direct reading, but their composition and charge balance are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Tables S2, S4; p. 7; Fig. 2a
- **Would settle it:** Measured Mn:Sb:Cr:K ratios together with a charge-balanced model (or neutron refinement) for each composition.
- **Summary:** A growing Mn2 deficit is shown by SCXRD; vacancy, its compensation and the bulk Mn content are inferred, not measured.

### C-08: Evolving Mn3+/Sb3+ disorder on Sb2 (headline)

**Claim (verbatim).** "accompanied by the evolution of … Mn3+/Sb3+ disorder on neighboring sites." (abstract)

**Internal evidence.** The evolving Sb2 electron deficit is well determined, given the Sb/Mn contrast (Table S2: Mn fraction 7.3(7) → 26.7(16) % for x = 6.67–25 %). Three parts of the claim go beyond it. The assignment to Mn, rather than Sb vacancies or Cr, is a model choice (B-05). The STEM-EDS corroboration cannot be resolved (C-04). And the valence labels "Mn3+/Sb3+" are inconsistent with charge balance and with the bond lengths (A-08): Sb2–O1 = 1.973 Å for a regular octahedron is short for Sb3+. The constancy of Sb2–O1 (1.973–1.977 Å) while the Mn fraction rises from 7 % to 27 % also needs explaining. Using the radii the paper gives (p. 8), Mn3+ is larger than the host would allow if the bond-length argument of D-06 held.

**Literature.** [40] abstract [C-001] reports Mn3+ only, without Sb valence.

**Alternatives.** Sb vacancies; Cr on Sb2; a different valence of the ions on Sb2.

**Standard practice.** As B-05 and A-08 (P-23, P-24).

**Strongest reading.** The electron count on Sb2 falls steadily with Cr content above x = 6.67 %, consistent with increasing Mn (or Cr) on Sb2; the valence assignment is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-08
- **Basis:** paper: Table S2; Table 1; Fig. 2b; p. 8
- **Would settle it:** Neutron diffraction for the Sb2 mixing and a site-resolved valence probe.
- **Summary:** An evolving Sb2 deficit is shown; its assignment to Mn3+ (vs vacancies, Cr or another valence) is not established.

### C-09: Site-specific formula

**Check.** The formula KSb2(Sb1-yMny)Mn1(Mn1-δ)2(Mn1-xCrx)6O19 (p. 8; Fig. 2c) places 6x Cr per f.u., while the nominal KSb3(Mn1-xCrx)9O19 has 9x. If all Cr sits on Mn3, its Cr fraction there is 1.5x, not x. The formula also drops the Mn3 deficit (B-01). A bookkeeping error that affects no stated conclusion.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8; Fig. 2c; p. 3
- **Would settle it:** Write the Mn3 term as (Mn1-1.5xCr1.5x)6, or redefine x.
- **Summary:** The site formula holds 6x Cr per formula unit against 9x in the nominal formula.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06, C-07, C-08
- Registry changes made in this phase: none
