# Group D: Low-temperature spectroscopy

### D-01: ZPL "a few meV", replicas resolved

**Check.** Fig. 3a (300 dpi crop) shows a ZPL at ≈664 nm with a shoulder at ≈663.5 nm and replicas at ≈669, 673, 677 and 685 nm (low frequency) and at ≈725 and ≈742 nm. From the ZPL at 664.2 nm (Fig. S7) these two lie 1263 and 1579 cm⁻¹ away by my calculation, inside "1300–1600 cm⁻¹" within the reading uncertainty (±0.5 nm). The main ZPL peak in the Fig. S7 zoom has FWHM ≈1 nm (≈2.8 meV, reading ±0.2 nm) with the shoulder included in a wider envelope, so "a few meV" holds. This is a time-integrated (30 s) spectrum of one emitter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the 12 K spectrum shows a ≈3 meV ZPL and resolved low- and high-frequency replicas.

### D-02: Low-frequency modes match PS

**Claim (verbatim).** "low-frequency vibrational modes match very well, again showing that the molecular nanoparticles preserve the main GQDs properties even at low temperature." (p. 5)

**Internal evidence.** Fig. S7 top overlays one NP spectrum and one PS spectrum (normalized, wavenumber axis). The replicas near −110 and −200 cm⁻¹ coincide in position. Their relative intensities do not: the lowest mode is 0.30 against 0.37 of the ZPL, and the replicas near −1260 and −1590 cm⁻¹ are 2.5–3 times stronger in the NP (my reading, ±0.5×). The NP ZPL also has a shoulder on its high-wavenumber side that the PS line lacks, so the PS line looks narrower in this plot. The text mentions only the low-frequency match. "Main GQD properties" is not defined.

**Literature.** [6] (C-006, not opened) is cited for the vibronic fingerprints; not used in this judgement.

**Alternatives.** Different spectral diffusion between the two emitters would change the apparent line shapes; one emitter each is a very small sample.

**Standard practice.** A "preserved properties" statement compares several emitters and all features (P-18, P-19).

**Strongest reading.** The positions of the two lowest-frequency replicas are the same in the NP and PS examples; relative intensities of the high-frequency replicas differ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S7 top
- **Would settle it:** an overlay of several emitters in each host, with intensities and widths.
- **Summary:** replica positions match; replica intensities and the ZPL shape do not.

### D-03: Four 12 K lifetimes

**Check.** Only one 12 K decay is shown (Fig. 3b, τ ∼ 2.8 ns; my digitization of its plotted fit gives 2.79 ns with a constant background of ≈66 counts). The other three values are not given individually. The stated range 2.7–3.27 ns lies within one standard deviation of the room-temperature mean (3.2 ± 0.6 ns), so "comparable" holds. N = 4 against 17–18.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the one decay shown and the quoted range lie within the room-temperature spread.

### D-04: Lifetime stability means non-radiative channels are negligible

**Claim (verbatim).** "The stability of the lifetime value as temperature decreases indicates that non-radiative channels must be negligible at room and cryogenic temperatures, with the fluorescence quantum yield remaining close to unity." (pp. 5–6)

**Internal evidence.** The data: four lifetimes at ≈12 K (2.7–3.27 ns, mean about 3.0 if the values are evenly spread; individual values not shown) against 17–18 at room temperature (3.2 ± 0.6 ns). With these numbers a difference below roughly 0.3–0.4 ns would not be detected (my estimate from the quoted spreads). A lifetime that does not change on cooling excludes thermally activated non-radiative decay (which would lengthen τ at low temperature). It does not exclude non-radiative channels that do not depend on temperature (energy transfer, a permanent quenching site, aggregates), and it does not fix the QY, which equals τ/τR: if τR itself changes with temperature, or is different in the NP (C-06), τ gives no QY. The data do not separate "QY ≈ 1 at both temperatures" from "QY = 0.6 at both". Fig. 3's lifetime is not combined with any direct QY estimate.

**Literature.** None needed.

**Alternatives.** A temperature-independent non-radiative rate; a temperature-dependent τR compensating a changing QY (unlikely, but not excluded).

**Standard practice.** A temperature series of τ at fixed emitters, and an independent QY or τR (P-7, P-12, P-25).

**Strongest reading.** There is no sign of a thermally activated non-radiative channel between room temperature and ≈12 K, to within ≈0.4 ns. Temperature-independent loss channels are not excluded and the QY is not constrained.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** B-05, D-03
- **Basis:** paper: pp. 4–6; Fig. 3b; Fig. S4 right
- **Would settle it:** a temperature series of lifetimes on the same emitters together with an absolute QY or radiative-lifetime measurement.
- **Summary:** a flat lifetime excludes thermally activated quenching only; it does not make the QY "close to unity".

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04 (for C-08)
- Registry changes made in this phase: none
