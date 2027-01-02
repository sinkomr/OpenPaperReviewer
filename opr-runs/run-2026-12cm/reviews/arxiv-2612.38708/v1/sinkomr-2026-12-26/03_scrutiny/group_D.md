# Group D: 297 nm laser irradiation

### D-01: degradation under 297 nm light

**Claim (verbatim).** "optical degradation was also observed under sub-bandgap CW laser irradiation at 297 nm" (Sec. III, p. 3)

**Internal evidence.** Fig. 4: UC1 falls from the reference 0.75 to 0.67 (1.2 kJ) and 0.56 (9.5 kJ, cumulative about 10.7 kJ) at 150 nm, a relative loss of 25 %. The spot is about 100 µm and the spectrometer aperture 500 µm. If the probe filled the aperture uniformly, the most an opaque 100 µm spot could remove is (100/500)^2 = 4 % of the signal; for a 100 µm by 500 µm slit image, about 16 %. A 25 % average loss needs a probed area below about pi(50 µm)^2/0.25, a diameter of about 200 µm or less. The paper says the probe size was not determined and that the average may underestimate the local loss. No cleaning of UC crystals is reported. The loss is not only an offset from the unnamed reference: UC1 itself falls from 0.67 to 0.56 at 150 nm between its two spectra, and UC2 from 0.69 to 0.56 after the 300 K re-irradiation.

**Literature.** Sub-gap, single-photon defect absorption in CaF2 has support in [21] (title only checked) [C-021].

**Alternatives.** Surface deposit over an area larger than the laser spot (vacuum 1×10^-7 mbar, long exposures); a very small probe that happens to sit on the spot. None is tested.

**Standard practice.** P-5, P-11: overlap of probe and damage should be known before loss is assigned to the spot.

**Strongest reading.** Both UC crystals lost transmission over long 297 nm exposures at 300 K. That this is damage inside the laser-irradiated volume is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Sec. II, p. 3
- **Would settle it:** Map transmission across the crystal with a probe smaller than the laser spot, before and after cleaning.
- **Summary:** The loss is seen, but its size is hard to reconcile with a 100 µm spot under a 500 µm aperture, and no cleaning test was made.

### D-02: laser damage comparable to lamp damage

**Claim (verbatim).** "At room temperature, an incident VUV energy of approximately 1 J causes significant transmission loss, and sub-bandgap 297 nm laser exposure induces comparable degradation." (abstract, p. 1)

**Internal evidence.** The fractional loss at 150 nm is about 35 % for DT after 1 J of lamp light and 25 % for UC1 after about 10 kJ of laser light, so the losses are of similar size at energies about 10^4 apart (and fluences nearer 10^6 apart, reviewer's arithmetic from the spot sizes). The abstract's sentence gives the 1 J and not the laser energy; Table I and Sec. II give it, so the omission alone would be Minor. The severity comes from D-01.

**Literature.** None needed.

**Alternatives.** As for D-01: the laser loss may not be bulk damage.

**Standard practice.** P-8: a comparison should state both doses.

**Strongest reading.** Both sources were followed by a transmission loss of similar fractional size, at very different energies and on different crystals.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Figs. 2 and 4; Table I
- **Would settle it:** State the laser energy beside the claim and establish D-01.
- **Summary:** 'Comparable' omits a four-order difference in energy and inherits the doubts on the laser loss.

### D-03: 110 K laser exposure stays near the reference

**Claim (verbatim).** "sample UC2 irradiated for 12 h at 110 K retained a transmission comparable to the unexposed reference across the entire VUV range within experimental uncertainty." (Sec. III, p. 4)

**Internal evidence.** UC2 at 110 K lies 0.04 below the reference at 130 nm and 0.06 below at 150 nm (Fig. 4); with ±0.05 on each curve this is within uncertainty. UC1 after 1.2 kJ lies somewhat farther below (0.09 and 0.08), which the text calls a minor reduction, although it had one eighth of the energy. UC1 at 9.5 kJ, the same energy as UC2, is 0.17–0.19 below.

**Literature.** None needed.

**Alternatives.** Different crystal (UC2 against UC1) and an unnamed reference crystal; probe position on the spot not recorded.

**Standard practice.** P-10, P-11, P-12: one crystal per temperature.

**Strongest reading.** The claim as worded, within experimental uncertainty, holds (Fig. 4; Sec. III, p. 4; Table I). A loss of about a third of UC1's would not be resolved, and whether the probe samples the spot is judged at D-01.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Same crystal and spot geometry at both temperatures with a matched probe and its own pre-irradiation spectrum.
- **Summary:** Within the error bars of the reference; a loss of about a third of the 300 K one would not be resolved.

### D-04: 87 kJ re-irradiation at 300 K

**Check.** The 87 kJ curve of UC2 lies on the 9.5 kJ curve of UC1 (Fig. 4), about nine times the energy for the same loss, which the paper does not discuss. Whether the same spot was re-used is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The two curves overlap.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
