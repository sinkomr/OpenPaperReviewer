# Group B: Induced superconducting gap

Re-read: p. 3 text; Fig. 2 rendered at 250 dpi; SI S2 and Fig. S5.

### B-01: Δ* ≈ 55 µeV from tunnelling peaks

**Claim (verbatim).** "In this regime, the superconducting gap is extracted from the position of the conductance peaks, yielding ∆∗ ≈ 55 µeV (Fig. 2(b))." (p. 3)

**Internal evidence.** Fig. 2(b) (V_G = −0.472 V) shows an inner pair of peaks at about ±50–55 µV, marked as a separation of 2Δ*, so Δ* is taken as eV at one inner peak. A second, outer pair of peaks sits at about ±120 µV, with negative-conductance dips between the two pairs. No uncertainty is given (P-3). For device C (Fig. S5(b)) the same procedure gives Δ* ≈ 30 µeV, against 82 µeV from MAR in the same device.

**Literature.** The SQPC is a Josephson junction, with proximitized regions on both sides of the constriction. For quasiparticle transport between two gapped electrodes, the first-order (n = 1) feature sits at eV = 2Δ and higher-order MAR at 2Δ/n; Carrad et al. place the n-th order MAR "in the region around 2∆/ne" [C-002]. Tosato et al. read coherence peaks at e|V| ≈ Δ* [C-009], but that is a different device geometry, not checked in detail here. The standard reference for subharmonic gap structure (Octavio et al. 1983 [C-007]) was not opened.

**Alternatives.** (i) The paper's reading: peaks at eV = ±Δ*, as for a normal–superconductor tunnel junction. (ii) The reading for a junction with two gapped sides: outer peaks at eV = ±2Δ* (Δ* ≈ 60 µeV), inner peaks the n = 2 MAR at eV = Δ* (Δ* ≈ 50–55 µeV). Both readings happen to give a similar number for device A. For device C they do not agree with each other or with MAR (30 vs 82 µeV). Nothing in the paper picks one reading over the other.

**Standard practice.** AH-5: name the expected peak positions for the junction geometry, assign every peak, and give an uncertainty. Not done.

**Strongest reading.** In device A, the tunnelling-regime spectrum near pinch-off has gap-related features consistent with an induced gap of roughly 50–60 µeV. The assignment of the inner peaks to ±Δ* is not justified for a junction with two gapped sides, and the same method gives an inconsistent value in device C.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b); Fig. S5(b); C-002
- **Would settle it:** a model of the tunnelling-regime spectrum for the S–QPC–S geometry (gap edge and MAR features) fitted to Fig. 2(b) and Fig. S5(b), with uncertainties.

### B-02: Δ*_0 = 76 µeV and T_c = 550 mK from MAR

**Claim (verbatim).** "Their temperature evolution (Fig. 2(d)) is used to extract both the induced superconducting gap ∆∗0 = 76 µeV and the superconducting critical temperature Tc = 550 mK by fitting the BCS relation [65]" (p. 3)

**Internal evidence.** In Fig. 2(d), the low-temperature MAR positions are about 155, 75 and 48 µV for n = 1, 2, 3. These give Δ = eV·n/2 ≈ 77, 75 and 72 µeV, consistent with 76 µeV and with assigning MAR at 2Δ/n. Δ*_0/k_BT_c = 76 µeV / 47.4 µeV = 1.60, close to the BCS 1.76. The fits follow the data up to ~400 mK. The n = 1 points lie above the fit near 450–520 mK, which makes T_c sensitive to the fit. No uncertainties are given (P-3, P-29). The temperature is the mixing-chamber temperature, and no electron temperature is stated (P-30, P-31). Fig. 2(c)'s colour bar is labelled "T (mK)" with ticks 0–0.5, which are K values (P-18; cosmetic).

**Literature.** For PtSiGe on Ge, Tosato et al. report "Δ * = 70.6 ± 0.9 μeV" from MAR and T_c ≈ 0.5 K [C-009], so the values are in the expected range.

**Alternatives.** Peak positions could be misassigned in order, but the 2Δ/n ratios across three peaks rule that out.

**Standard practice.** Fit uncertainties and the thermometry statement are missing. They are optional for a value that is not a headline claim.

**Strongest reading.** As written, with an unstated uncertainty of perhaps a few µeV and a few tens of mK.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(c,d); C-009

### B-03: similar in two devices and in agreement with PtSiGe JJ values

**Check.** Device C gives Δ* = 82 µeV and T = 560 mK from MAR (Fig. S5(d)), within 10 % of device A. Tosato et al. [33] report Δ* = 70.6 µeV and T_c ≈ 0.5 K for PtSiGe on a Ge quantum well [C-009], which agrees. [36] was not opened, but it is not needed, since [33] already carries the comparison.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-04: gap increasing with transmission and density

**Claim (verbatim).** "The varying gap size is also consistent with previous studies reporting an increase in the induced gap with increasing channel transmission and carrier density [66, 67]" (p. 3)

**Internal evidence.** The "varying gap" is the difference between Δ* ≈ 55 µeV (tunnelling, near pinch-off) and 76 µeV (MAR, V_G = −0.6 V). These come from two different methods, and B-01 shows that the tunnelling extraction is ambiguous. In device C the gap from the same two methods differs by a factor of 2.7. The paper has no gate-resolved measurement of the gap with one method.

**Literature.** [66] and [67] were not opened; their record titles concern electrostatic control of the proximity effect and a hard gap in a 2D hybrid. Tosato et al. note that "the induced superconducting gap varies with the constriction gate voltage" in PtSiGe–Ge [C-009], so a gate-dependent gap in this material is plausible.

**Alternatives.** The difference between 55 and 76 µeV may come from the method (tunnelling vs MAR; peak assignment, see B-01) and not from the gate voltage. Nothing in the paper separates the two.

**Standard practice.** Track the same feature (e.g. the n = 1 MAR) across gate voltage.

**Strongest reading.** A gate-dependent induced gap is plausible and consistent with the literature, but the paper's own evidence for it compares two different extraction methods.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-01
- **Basis:** paper: Fig. 2(b,d); Fig. S5; C-009
- **Would settle it:** the MAR-derived gap at several gate voltages from pinch-off to the third plateau.

### B-05: device C "comparable" tunnelling gap

**Claim (verbatim).** "The tunneling spectroscopy reveals a comparable induced superconducting gap of ∆∗ ≈ 30 µeV, while the temperature evolution of the MAR features yields values of ∆∗ = 82 µeV and T = 560 mK in good agreement with those obtained for device A." (SI S2, p. 13)

**Internal evidence.** The MAR values (82 µeV, 560 mK) agree with device A (76 µeV, 550 mK). The tunnelling value of 30 µeV is not comparable to device A's 55 µeV (a factor of 1.8), nor to device C's own MAR value (a factor of 2.7). The claim's first part is not borne out by its own numbers.

**Literature.** Not needed.

**Alternatives.** Different pinch-off conditions or peak assignment (B-01) could explain the spread. The paper does not discuss them.

**Standard practice.** Report both values with uncertainties and explain the difference.

**Strongest reading.** The MAR gap and T_c agree between devices A and C. The tunnelling-regime gap does not (30 vs 55 µeV).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI S2; Fig. S5(b,d); Fig. 2(b)
- **Would settle it:** the tunnelling spectra of A and C analysed with the same peak assignment, with uncertainties.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02 (D-01, A-06), B-04 (C-09)
- Registry changes made in this phase: none
