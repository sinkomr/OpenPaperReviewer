# Group E: Nernst scaling and significance

### E-01: Two-band low-field Nernst formula

**Check.** Re-derived from S1-S8: ν(σe+σh)² = (µe+µh)(σe α_h - σh α_e), which with the Mott relation and γ taken as magnitudes gives S10. It holds for energy-independent Lorentzian pocket tensors at low field with degenerate carriers, which "exact" and "without any assumption" overlook; "exact" refers to the relative magnitudes of the pockets.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The algebra is correct within the model.

### E-02: Compensation of conductivity and Fermi-energy ratios

**Claim (verbatim).** "This scaling originates from a compensation between the electron-to-hole conductivity ratio and the Fermi-energy ratio" (Abstract)

**Internal evidence.** S14 states σe/σh ≈ EF,e/EF,h "within a factor of order unity". σe/σh from Fig. 2e,f is 0.008-0.042 and moves by a factor of 5 with temperature without order; EF,e/EF,tot = (20-30)/600 = 0.033-0.05 is a constant. Their quotient runs from about 0.8 to 6. σe/σh contains the mobility ratio, which depends on scattering; no argument ties it to Fermi energies. EF,e is not established for the measured pocket (E-03). Without S14, S13 predicts ν/T = 283 (µe/EF,e)(σe/σh): 0.065 µV K^-2 T^-1 at 11.1 K (EF,e = 25 meV) against 0.68 measured.

**Literature.** No source is cited or known to this review that derives σ1/σ2 ≈ E1/E2 for unrelated pockets.

**Alternatives.** Numerical coincidence at some temperatures.

**Standard practice.** A scaling claim needs the relation tested across samples or systems with varied disorder (P-4, P-7).

**Strongest reading.** In this analysis the two ratios are of the same order at some temperatures.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. S13-S14, Fig. 2e,f, Fig. S3
- **Would settle it:** Samples of different mobility: the relation predicts that σe/σh does not change with disorder.
- **Summary:** A coincidence of two estimated numbers is presented as the physical origin of a scaling law.

### E-03: Electron pocket Fermi energy

**Claim (verbatim).** "The electron pocket, arising from a band crossing near the A point, has a much smaller Fermi energy EF,e ≈ 20–30 meV." (Note 2)

**Internal evidence.** Note 2 gives no derivation, but the calculated bands of Fig. 1b (inset) do dip below the Fermi level near A by an amount of order tens of meV (read by eye), which supports the order of magnitude for the calculated band. It does not connect that band to the fitted pocket: with ne = 1e16 cm^-3 and a parabolic isotropic band, EF = 0.17 meV × (me/m*), so 25 meV needs m* ≈ 0.007 me (0.02 me at 5e16). No mass is reported for this pocket. The calculation is for the antiferromagnetic phase, below 4 K. If EF,e were 20-30 meV (230-350 K), the electrons would be non-degenerate at the upper temperatures, where Eq. S4 is still applied.

**Literature.** Takahashi et al. quote in-plane band masses of 0.14-0.88 me from DFT [C-001], which at 1e16 cm^-3 would put EF near 1 meV.

**Alternatives.** A much lighter band crossing at A, or a calculated Fermi level that differs from that of the crystals.

**Standard practice.** Quantum oscillations or a quoted DFT pocket depth and mass (P-8, P-15).

**Strongest reading.** The calculated bands near A are consistent with an energy of some tens of meV; that the measured pocket has it is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, Note 2; C-001
- **Would settle it:** Quantum-oscillation frequency and cyclotron mass of the pocket.
- **Summary:** Of the order seen in the calculated bands, but hard to reconcile with the fitted density.

### E-04: Hole Fermi energy from γ

**Claim (verbatim).** "Here, EF,h is estimated to be ∼0.6 eV from the electronic specific-heat coefficient γ" (p. 5; Note 4)

**Internal evidence.** With a = 4.77 and c = 8.24 Å [C-003], γ = 0.51 mJ mol^-1 K^-2 and n = 1e21 cm^-3 give TF ≈ 6500 K, 0.56 eV: the arithmetic is right. The γ is attributed to Ref. [16].

**Literature.** The preprint of Ref. [16] reports no measured γ: it computes 0.47-1.17 mJ mol^-1 K^-2 from the DFT density of states and says the electronic jump cannot be seen against the magnetic specific heat [C-001]. The published article was not opened. A preprint on Pb-flux crystals fits γ = 0.1 [C-002].

**Alternatives.** With γ from 0.1 to 1.17 and n from 5e20 to 1e21 the same formula gives about 0.1 to 3 eV.

**Standard practice.** A measured γ with uncertainty for these crystals (P-2, P-8).

**Strongest reading.** A hole Fermi energy of a fraction of an eV to a few eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Note 4; C-001; C-002
- **Would settle it:** Low-temperature specific heat of the measured crystals in saturating field, or quantum oscillations.
- **Summary:** The order of magnitude is plausible; the value 0.6 eV rests on a γ the opened version of the source does not measure.

### E-05: The scaling ν/T ∝ µe/EF,tot

**Claim (verbatim).** "the Nernst coefficient follows a scaling ν/T ∝ µe/EF,tot" (Abstract; summary)

**Internal evidence.** Low-field slopes of Fig. S3 give ν/T = 0.79, 0.68, 0.79, 0.81, 0.75, 0.31, 0.11, 0.047, 0.009 µV K^-2 T^-1 from 6 to 302.6 K, while µe (Fig. 2f) is 11, 7.8, 8.0, 6.6, 4.9, 3.0, 2.7, 2.0, 1.0 T^-1. From 6 to 52 K µe falls 2.3 times and ν/T is flat. From 102.6 to 302.6 K µe falls 3 times and ν/T falls about 35 times. EF,tot is one constant, so the scaling requires ν/T ∝ µe, which these values do not show. The five EF,tot stars of Fig. 3e, whose positions match µe at 6-51.9 K, do not rise with µe either.

**Strongest reply from the paper.** Eq. (5) is an approximate equality, and on the logarithmic axes of Fig. 3e the values lie near the line: measured over 283 µe/EF,tot (0.6 eV) is 0.22-3.8 over nine temperatures, and 1.1-3.0 for the five plotted stars. That is agreement in magnitude at a chosen EF,tot. It is not a scaling: the ratio changes 17-fold with temperature, and the magnitude rests on a γ that the opened version of its source does not report (E-04) and on preferring EF,tot to EF,e through an argument that is not established (E-02).

**Literature.** The relation ν/T ≈ (π²kB²/3e)µ/EF is a low-temperature estimate for a degenerate metal [C-004].

**Alternatives.** Order-of-magnitude closeness arises from the chosen EF,tot.

**Standard practice.** Data at all temperatures or only the low-T limit, with uncertainties, and several samples (P-6, P-14).

**Strongest reading.** For EF,tot = 0.6 eV, ν/T is within a factor of about 5 of 283 µe/EF,tot; no proportionality to µe is shown.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. S3, Fig. 2f, Fig. 3e; C-004
- **Would settle it:** ν/T extrapolated to T → 0 for crystals of different mobility.
- **Summary:** The paper's own ν/T does not follow µe over temperature; only the magnitude is comparable, for a chosen energy scale.

### E-06: Collapse with EF,tot

**Claim (verbatim).** "whereas those plotted with EF,tot collapse onto the expected scaling" (p. 5, Fig. 3e)

**Internal evidence.** Fig. 3e has five filled stars (vector read) with ν/T = 0.39-0.58, at horizontal positions matching µe/EF,tot for 6-51.9 K. They lie 1.1-3.0 times above the dashed line, so on the figure's nine-decade axis they sit close to it. They form a flat cluster, while µe/EF,tot varies 2.3-fold, so they do not follow its slope. Sxy was measured at ten temperatures and low-field fits are shown at nine; 102.6-302.6 K are not plotted. Their low-field slopes (0.31 to 0.009) lie 2.6 to 0.22 times the line: also within a factor of about 5, but falling much faster than µe. The definition of ν is not stated, and the star values differ from the Fig. S3 slopes (0.68-0.81 at 6-51.9 K) by up to a factor of about 1.7.

**Literature.** The benchmark points are low-temperature values [C-004].

**Alternatives.** The closeness follows from the choice of EF,tot.

**Standard practice.** Plot every temperature or state the rule (P-6, P-10, P-14).

**Strongest reading.** The five plotted points lie within a factor of about 3 of the line.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e, Fig. S3
- **Would settle it:** Fig. 3e with all temperatures, the definition of ν and error bars.
- **Summary:** The plotted points are near the line but do not follow its slope, and four temperatures are left out.

### E-07: Deviation with EF,e

**Claim (verbatim).** "The data obtained with EF,e clearly deviate from the dashed line" (p. 5, Fig. 3e)

**Internal evidence.** For the same ν/T and µe, changing EF,tot to EF,e moves a point right by EF,tot/EF,e = 20-30. In the vector figure the open stars are displaced from the filled stars at the same height by factors of 3e4 to 1.7e5. With µe in T^-1 and EF,e = 230-350 K, µe/EF,e is about 0.003-0.05, not 47-187 T^-1 K^-1. The displacement is not one constant factor, so a single unit error does not account for it. Placed with Note 2's values, the five points would lie about 6-25 times below the line.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Units and recomputation (P-9, P-10).

**Strongest reading.** With EF,e the points still miss the line, by about one decade.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3e, Fig. 2f, Note 2
- **Would settle it:** Replot with consistent units.
- **Summary:** The stated deviation survives a correct replot, but the plotted points are wrong by three to four decades.

### E-08: Single-band scaling "derived rigorously"

**Claim (verbatim).** "the conventional Nernst scaling ν/T ∝ µ/EF [13, 14], derived rigorously for single-band systems" (p. 1, introduction)

**Internal evidence.** Introductory statement.

**Literature.** Behnia and Aubin give it as an estimate (ν of order (π²/3)(kB/e)(kB T/εF) µ) that applies at low temperature [C-004]. Ref. [13] was not opened.

**Alternatives.** Not applicable.

**Standard practice.** State the conditions (P-14).

**Strongest reading.** A semiclassical order-of-magnitude relation for degenerate single-band carriers at low temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** Nothing further: reword.
- **Summary:** It is an order-of-magnitude estimate, not a rigorous law.

### E-09: A scaling for asymmetric multiband systems

**Claim (verbatim).** "Establishing a Nernst scaling for asymmetric multiband systems" (Title; Note 2)

**Internal evidence.** One compound, an unnumbered set of crystals, and a cancellation (E-02) that the note itself calls "not a generic identity" yet extends to "the broad class" of such systems. The scaling fails over temperature in the one system studied (E-05).

**Literature.** No independent system is tested; the comparison points in Fig. 3e are the review's single-scale examples [C-004].

**Alternatives.** Coincidence in one material.

**Standard practice.** Tests on several materials or controlled disorder (P-7, P-8).

**Strongest reading.** A two-band Boltzmann expression (S10) that can be applied to other systems.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-02, E-05
- **Basis:** paper: Note 2, Fig. 3e, Fig. S3
- **Would settle it:** The same test on other compounds with independently measured pocket parameters.
- **Summary:** No general scaling is established.

### E-10: Design principle

**Claim (verbatim).** "offers a guiding principle for low-field transverse thermoelectric design" (Abstract, last sentence)

**Internal evidence.** Asserted. S10 itself does indicate that a high-mobility, low-Fermi-energy minority pocket raises ν in proportion to its conductivity share.

**Literature.** Refs. [28], [29] were not opened.

**Alternatives.** Not applicable.

**Standard practice.** A figure of merit or design rule with numbers (P-7).

**Strongest reading.** The two-band formula can guide estimates.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-05
- **Basis:** paper: Abstract, summary
- **Would settle it:** A stated design rule tested on a second material.
- **Summary:** Rests on the scaling, which is not established.

## Group E summary

- Verdicts: 1 Supported, 5 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03, E-04, E-05
- Registry changes made in this phase: none
