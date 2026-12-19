# Group E: Work function, XPS and threshold relations

### E-01: CPD work functions

**Check.** Table S3: PH, NH, NL 4.22/4.20/4.11 (n1), 4.22/4.22/4.18 (n2), 4.18/4.19/4.11 (n5) eV; spread within a series 0.04–0.11 eV, which is within about 2σ of the ± 50 mV remounting error; PL 4.76, 4.62, 4.80 eV, the largest in each series (but varying by 0.18 eV across series). The absolute scale rests on an Au value assigned in each series (S2), and differences between samples within a series are said not to depend on it. The claim is as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Table S3 supports "agreed within 0.1 eV" and PL largest.

### E-02: Common surface Fermi-level position from XPS

**Claim (verbatim).** "The XPS Si 2p binding energies of the four HF-treated samples agreed within 0.11 eV, suggesting that the Fermi level is pinned at a common position at the surface" (Sec. 4.4, p. 7)

**Internal evidence.** Table S2: 99.41 (PL), 99.45 (PH), 99.50 (NH), 99.52 (NL) eV, spread 0.11 eV, while the bulk Fermi levels of PL and NL differ by about 1.1 eV (S2). No uncertainty on the binding energies is given, and the energies are referenced to adventitious carbon C 1s set to 284.9 eV (S1), with the note that "only relative positions are used". One XPS spectrum per sample, from separately HF-treated pieces.

Speculation, flagged as such: if the adventitious carbon layer is aligned to the vacuum level and not to the Fermi level, then referencing all spectra to a fixed C 1s value adds a shift equal to the sample work-function difference, and PL's Φ is 0.6–0.7 eV above the others (Table S3). Equal C-referenced Si 2p energies would then not imply equal (EF − EVBM) at the surface. I recall that the literature on C 1s referencing reports spreads of up to about 1 eV (C-008, reached as metadata only, so unverified); the effect on this paper depends on assumptions I cannot check, and the sensitivity is direct: a shift of 0.1–0.7 eV changes the inference from "pinned" to "not pinned". It would be falsified by XPS referenced to the Fermi edge of an Au contact or a Si 2p vs valence-band-maximum measurement on the same sample.

**Literature.** C-008 only as a pointer.

**Alternatives.** Charging, differential band bending under X-rays, different carbon overlayers.

**Standard practice.** Fermi-level pinning claims usually rest on binding energies referenced to the Fermi level with a stated uncertainty (P-5, P-27).

**Strongest reading.** The C 1s-referenced Si 2p binding energies of the four samples agree to 0.11 eV, with no stated uncertainty and an unverified referencing assumption; the paper words the pinning as "suggesting".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Blocked by:** none
- **Basis:** paper: Table S2; S1; S2; Table S3
- **Would settle it:** Si 2p binding energies referenced to the Fermi edge of a metal in electrical contact with each wafer, with repeated spectra and stated uncertainty.
- **Summary:** equal C 1s-referenced energies are suggestive; referencing is unverified and uncertainty is not given.

### E-03: Ith − Φ of 0.9–1.0 eV for PH, NH and NL

**Check.** Table S4: Ith − Φ at the start is 0.92 (PH), 0.88 (NH), 1.03 (NL) eV; "0.9–1.0" is right to rounding. S4 states that the values are upper estimates of EF − EVBM because Ith can lie above the indirect threshold when transitions overlap. "Consistent with" is hedged; the pinned-Fermi-level part rests on E-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the table values give 0.88–1.03 eV; the interpretation is hedged and stated as an upper estimate.

### E-04: For PL, Ith ≈ Φ

**Claim (verbatim).** "For PL, Ith ≈ Φ, which suggests emission from occupied states near the Fermi level, consistent with the low-threshold component in Section 4.3." (Sec. 4.4, p. 8)

**Internal evidence.** Table S4: PL Ith (start) 4.60 eV against Φ 4.80 eV before the series, so Ith − Φ = −0.20 eV; against Φ after a single scan in series n1 (4.40 eV), Ith − Φ = +0.20 eV; at the end, +0.38 eV. PL's Φ varies by 0.18 eV between series (4.62–4.80), the remount error is ± 0.05 eV, and Φ falls by 0.36–0.37 eV within 1–5 PYS scans (Table S3), so Φ during the first scans is not known to better than about ± 0.2 eV. In the other samples Ith − Φ stays within about 0.1 eV over the series; for PL it moves by 0.58 eV (start to the end of 99 measurements; the paper notes that this includes measurements 61–99). If PL emitted from states at EF, Ith would equal Φ throughout and would follow its 0.36–0.78 eV fall; Ith falls by 0.21 eV (measurements 1 to 58–60, Table S4). So "≈" is reliable to about ± 0.3 eV at one time point and does not hold as a persistent relation.

**Literature.** none.

**Alternatives.** Coincidence at the start; Ith as the threshold of a different component; Φ evolving during the first scan.

**Standard practice.** A threshold-versus-Φ identity needs Φ measured in the same state as the PYS (P-3, P-4, P-15).

**Strongest reading.** At the start of the PL series the threshold is within a few tenths of an eV of the work function measured before the series; the paper words it as "suggests".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Table S3; Table S4; S2
- **Would settle it:** CPD on PL immediately before and after each of the first few PYS scans, on the same mount.
- **Summary:** Ith − Φ is −0.2 to +0.4 eV depending on when Φ is taken; Ith does not follow Φ as in the other samples.

### E-05: Ith follows the vacuum level for PH, NH, NL

**Check.** Table S4: ΔIth = −0.32 (PH), −0.29 (NH), −0.27 (NL); ΔΦ = −0.22, −0.28, −0.17. Differences 0.10, 0.01, 0.10 eV: "within about 0.1 eV" holds, with Ith falling more than Φ in two of the three. The remount error is ± 0.05 eV. Three samples and one series.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the Table S4 differences are within 0.1 eV for three samples.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02 (E-03)
- Registry changes made in this phase: none
