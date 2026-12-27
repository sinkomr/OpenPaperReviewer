# Group B: Steady-state evidence for energy transfer

### B-01: J-band unchanged on adding ATTO 590

**Check.** Fig. 3c overlays five absorption spectra at constant donor concentration. The J-band peak (about 0.46) and width coincide within the thickness of the lines; the long-wavelength shoulder grows with loading, as expected for added dye. No quantitative width or peak position is tabulated, but the overlay is clear.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3c shows an unchanged J-band across the loading series.

### B-02: Correlated donor loss and acceptor gain

**Check.** Fig. 3e (λexc = 450 nm) shows the 586 nm band falling monotonically with loading (read: 175.5, 100.1, 76.1, 58.5, 37.9 in units of 10^4 cps, ± 1.5) and the 620 nm band rising (about 30 for 19:1). Quenching 1 - I/I0 = 43.0, 56.6, 66.7, 78.4% (± 1 point). Excitation at 450 nm is far from the J-band, so both species are excited through their weaker bands; the donor-only sample is the right reference. Fig. 3e and Fig. 4a carry the same "x10^4 cps" label but differ by a factor of 10 in the donor-only peak (about 175 against about 17.5); the ratios are consistent between them, so this is a labelling or scaling slip (Cosmetic; see Q-7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Monotonic donor quenching and acceptor growth across four loadings.

### B-03: Donor excitation feature in the acceptor-monitored PLE

**Claim (verbatim).** "This indicates that excitation absorbed by the J-aggregate increasingly contributes to emission detected in the ATTO 590 spectral region." (p. 9)

**Internal evidence.** Fig. 3d: with emission monitored at 620 nm, the 586 nm excitation feature rises from about 3 (donor-only, dashed, which is the donor's own emission tail in the detection window) to about 8, 10.5, 16.3 and 19 (x10^4 cps, ± 0.5) as loading goes from 90:1 to 19:1. A growing J-band feature in the acceptor-monitored excitation spectrum is the standard signature that J-band excitations end up as acceptor emission. The excitation spectra are not normalised to the absorption spectrum, so a quantitative efficiency was not extracted from them.

**Literature.** Standard method [C-006]; the benchmark text was not opened.

**Alternatives.** (i) Reabsorption of donor emission by ATTO 590: with about 8 µM dye at most (88 µL × 1.29 mM, one acceptor per 19 TDBC, in 710 µL), an extinction near 10^5 M^-1 cm^-1 (typical of this dye class; the value used in the paper is not stated) and a 0.1 mm path, the single-pass absorption of 586 nm light by the dye is of order 1% (my estimate, speculative in the extinction value); this cannot give a 75% effect. (ii) The donor tail inside the 620 nm window: seen in the donor-only trace and smaller than the increments. (iii) Direct dye absorption near 586 nm: part of the dye's own band, a smooth feature, not the narrow J-band peak.

**Standard practice.** PLE compared with absorption (P-13, P-24). Not done quantitatively; the qualitative claim does not need it.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d; C-006
- **Summary:** A J-band feature grows in acceptor-channel PLE with loading, and reabsorption is too small to explain it.

### B-04: Loading dependence argues against static perturbation

**Claim (verbatim).** "The systematic evolution of the spectra with acceptor loading further argues against a simple static perturbation of the donor and instead supports increasing coupling between the two components as the number of surface bound acceptors is increased." (p. 9)

**Internal evidence.** From Fig. 3e the quenching is 43.0, 56.6, 66.7, 78.4%. For a transfer rate proportional to acceptor density, E/(1 - E) = k_ET τD should be proportional to the loading (acceptors per donor). Values: E/(1-E) = 0.75, 1.31, 2.00, 3.63 for loadings 1/90, 1/63, 1/44, 1/19; divided by loading: 67.8, 82.3, 88.0, 69.0. Constant within about ±15%, against a reading uncertainty of about 5-8% on E/(1-E) and loading uncertainties (A-08) of 25% or more. So the data are compatible with a rate proportional to acceptor number. A static perturbation of the J-band would not track loading this way while the absorption stays fixed (B-01).

**Literature.** None needed.

**Alternatives.** A quencher that scales with acceptor number but is not ET (e.g. charge transfer) would give the same trend; PLE (B-03) and the acceptor emission gain (B-02) argue for ET.

**Standard practice.** Efficiency versus acceptor density is the usual check (P-24). The authors show spectra but give efficiencies for 19:1 only (Q-9).

**Strongest reading.** Donor quenching increases with ATTO 590 loading in proportion to it within about 15%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e; own recomputation
- **Summary:** Quenching follows loading, with E/(1-E) per acceptor constant within about 15%.

### B-05: Mutually consistent steady-state evidence for energy transfer

**Claim (verbatim).** "provide mutually consistent steady state evidence for energy transfer within the silica-encapsulated TDBC-ATTO 590 hybrids" (p. 9)

**Internal evidence.** Four observations point the same way: unchanged J-band (Fig. 3c), loss of donor emission and gain of acceptor emission with loading (Fig. 3e), a J-band feature in the acceptor PLE (Fig. 3d), and a lifetime shortening of the donor (Fig. S10; Group C). The PLE feature is the observation that needs donor-to-acceptor flow and is not explained by quenching alone.

**Literature.** Standard methods [C-006].

**Alternatives.** Non-FRET quenching by the dye (charge transfer), reabsorption, disruption of the aggregate by the dye or by free APTES, and light scattering changes. Reabsorption is small (B-03); the absorption spectra show no disruption (B-01); the PLE feature excludes pure quenching. No control uses an unlabelled or unreactive dye, so a contribution from a non-FRET quenching channel to the donor loss cannot be bounded; it cannot account for the acceptor-channel PLE. The claim is about energy transfer occurring, not about its mechanism's quantitative share.

**Standard practice.** Donor-only, acceptor-only and donor-acceptor samples, plus PLE (P-6, P-13, P-25). Acceptor-only and donor-only were used; the non-FRET control was not.

**Strongest reading.** Energy transfer from the J-aggregate to ATTO 590 occurs in these hybrids.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c, 3d, 3e, Fig. S10
- **Summary:** Absorption, donor loss, acceptor gain, acceptor-channel PLE and lifetimes all agree that J-band excitation reaches ATTO 590.

## Group B summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05, B-02
- Registry changes made in this phase: none
