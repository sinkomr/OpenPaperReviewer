# Group D

### D-01: Mass ranges searched

**Claim (verbatim).** "We report the results of an experimental search for ultralight axion-like dark matter in the mass ranges 19.5–20.5 and 21.5–22 neV." (Abstract)

**Internal evidence.** E = h f: 4.6–5.0 MHz is 19.02–20.68 neV; 5.2–5.3 MHz is 21.51–21.92 neV. Fig. 7 covers 4.568–4.767, 4.788–4.970 and 5.232–5.292 MHz: 18.89–19.71, 19.80–20.55 and 21.64–21.89 neV. 19.5 neV is 4.715 MHz.

**Literature.** The published version's abstract gives 18.9–20.6 and 21.6–21.9 neV [C-007].

**Alternatives.** Not applicable.

**Standard practice.** Masses follow from the covered frequencies (P-6).

**Strongest reading.** Within 19.5–20.5 neV, the search covered all but 19.71–19.80 neV, and it also covered 18.9–19.5 neV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7; C-007
- **Would settle it:** Quote the coverage of Fig. 7.
- **Summary:** The stated ranges omit 18.9–19.5 neV and include uncovered intervals.

### D-02: Frequency bands

**Claim (verbatim).** "calibrated with pulsed magnetic resonance measurements covering two frequency bands (4.6–5.0 and 5.2–5.3 MHz)" (Abstract)

**Internal evidence.** Fig. 7 has nothing at 4.767–4.788, 4.970–5.0, 5.2–5.232 or 5.292–5.3 MHz. The text also gives calibration as 4.6–5.2 MHz (pp. 4, 5) while the search reaches 5.3.

**Literature.** The published abstract gives 4.57–4.97 and 5.23–5.29 MHz [C-007].

**Alternatives.** Not applicable.

**Standard practice.** State covered intervals and gaps (P-6).

**Strongest reading.** Three intervals totalling 0.44 MHz: 4.568–4.767, 4.788–4.970, 5.232–5.292 MHz.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7; C-007
- **Would settle it:** A list of the 22 field points and covered intervals.
- **Summary:** Covered intervals are narrower than and offset from the stated bands.

### D-03: Coupling bound of 4×10⁻⁴ GeV⁻²

**Claim (verbatim).** "We establish the upper bounds |gd | < 4 × 10−4 GeV−2 with 95 % confidence in these frequency bands." (Abstract; Sec. IV)

**Internal evidence.** (i) Fig. 7 reaches 4e-4 only near some minima; cusps are 4.7–6e-4 in bands 1–2 and up to ≈7.4e-4 in band 3. The caption says 'on the order of'. (ii) The scallop ratio (cusp/minimum ≈1.3 at ±10 kHz) matches a Lorentzian of FWHM ≈35 kHz, i.e. Fig. 4, not the 9 kHz line (A-11). (iii) The stated conversion uses the threshold, not 5σ (C-06), and Eq. (1) lacks a prefactor (B-01). (iv) Estimate at 4757 kHz: a0 = sqrt(2ρ)/m ≈ 1.34e-4 GeV; Ω = g_d a0 E*/ħ ≈ 1.8 rad/s at g_d = 4e-4; V = α Ω λ = 3.6 mV × 1.8 × 18.4 µs ≈ 0.12 µV; V²/2 ≈ 0.0073 µV² against σ ≈ 0.0226 µV² (Fig. 5), SNR ≈ 0.3. SNR 5 then needs g_d ≈ 1.6e-3, or 8e-4 if λ = T2 = 35 µs. This assumes the filtered PSD is normalized so a signal contributes its mean-square voltage and that Fig. 5 represents the combined data at that field; combining neighbouring fields would gain at most about 1.2.

**Literature.** Ref. [58] and [61] set the 95 % limit at the 5σ signal [C-001, C-002].

**Alternatives.** The estimate may miss how the filtered PSD is normalized, or the limit may use more data than Fig. 5 shows; the paper gives no formula to check. The verdict rests on Fig. 7, not on this estimate.

**Standard practice.** Give the conversion, its inputs and an uncertainty budget; Fig. 7 has no uncertainty band, and the ≈50 % E* uncertainty is stated (P-1, P-2, P-8).

**Strongest reading.** No axion signal was found; a frequency-dependent bound exists whose plotted values are 4–7e-4 and whose absolute scale is uncertain by at least tens of per cent and possibly a factor of a few. A bound of order 1e-3 is plausible.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fig. 5, Fig. 7, Sec. III; C-001; C-002
- **Would settle it:** The limit formula with numbers for one field, and injections at 4e-4.
- **Summary:** The figure exceeds 4×10⁻⁴ over much of the range, and the absolute scale cannot be reproduced from the paper.

### D-04: No discovery

**Check.** All 8484 candidates were removed (8226 + 258). This is a report of the outcome; the strength of the exclusion is judged in D-03 and the vetoes in C-04 (P-5).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III, IV
- **Summary:** The counts leave no surviving candidate.

### D-05: E* uncertainty

**Check.** Ref. [58] estimates ≈50 % theoretical uncertainty in E* [C-001]; g_d scales as 1/E*. It is not drawn in Fig. 7 (P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV; C-001
- **Summary:** Caveat stated and matches the source.

### D-06: Room for improvement

**Check.** By the Curie law, cooling from 4 K to 0.1 K raises Mz about 40-fold, and g_d scales inversely with signal if T1 permits (Ref. [60] on T1 control [C-003]). The claim says 'potential'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, Eq. (2); C-003
- **Summary:** Polarization scaling alone allows more than one order of magnitude.

### D-07: Sensitivity in the neV range

**Check.** The apparatus sets some bound at 19–22 neV; how strong is judged in D-03. The sentence makes no numerical claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Summary:** A search with finite sensitivity was carried out.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
