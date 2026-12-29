# Scrutiny, group C: Critical current

### C-01: Two orders of magnitude

**Claim (verbatim).** "the critical current density falls by about two orders of magnitude before the line becomes resistive at 4.2 K" (Abstract)

**Internal evidence.** Lines carry 0.08–1 MA/cm² (Fig. 5). The factor uses 30 MA/cm² for unimplanted Nb, never measured on these films. Sec. 3.4 also says that below about 5.5 K the electrode switched before the 5e11 line, so the electrodes' own switching current density there was of order the line values, far below 30 MA/cm². The cause of that switching is not identified.

**Literature.** [27] (preprint) reports 3e7 A/cm² measured in etched Nb stud-vias, about 250 nm and smaller studs, not a design value for wires [C-002]; no such value was found in the preprint of [18] [C-003].

**Alternatives.** Electrode switching by heating or a weak point elsewhere would limit the usable reference far below the depairing scale.

**Standard practice.** Measure an unimplanted electrode of the same geometry at 4.2 K (P-5, P-21).

**Strongest reading.** Implanted lines reach J_C of order 0.1–1 MA/cm² below their Tc, probably far below clean Nb; the ratio is not measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.4; paper: Fig. 5; C-002; C-003
- **Would settle it:** I-V of an unimplanted electrode on each chip at 2 and 4.2 K.
- **Summary:** Line J_C is measured; the unimplanted J_C it is compared with is not.

### C-02: J_C of the 2 K example

**Check.** 750 µA over 2.0e-9 cm² is 0.375 MA/cm²; switching currents in Fig. 5a agree. The nominal cross section overstates the area under an 87 nm trench, as the paper's Sec. 2.3 implies.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Summary:** 750 µA / 2e-9 cm² = 0.375 MA/cm².

### C-03: Design J_C of Nb

**Claim (verbatim).** "the design value of JC for unimplanted Nb in the MIT Lincoln Laboratory process is approximately 30 MA/cm² [18, 27]" (Sec. 3.4)

**Internal evidence.** Used as the reference for the 80-fold and two-orders statements.

**Literature.** [27] preprint: J_C = 3e7 A/cm² measured on Nb stud-vias in liquid helium [C-002]. [18] preprint concerns junctions and patterning; no unimplanted Nb wire J_C was found [C-003]. Published versions were not opened.

**Alternatives.** The value may appear in process design rules not cited.

**Standard practice.** Cite the design document or measure.

**Strongest reading.** Nb structures from this laboratory have carried about 30 MA/cm².

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-003
- **Would settle it:** The design-rule source or a measurement.
- **Summary:** The preprints give a measured stud-via value of that size, not a wire design value.

### C-04: 4.2 K values at 1e12

**Claim (verbatim).** "At 1 × 10¹² ions/cm, JC at 4.2 K is 0.25, 0.32, and 0.33 MA/cm² on three electrodes on both sides of the chip." (Sec. 3.4)

**Internal evidence.** The passage is in the 100 nm film discussion. Fig. 5c (9.1e17) shows two electrodes and no 4.2 K point. 1000 nm: 0.23 at 4.0 K and 0.107 at 4.25 K, so about 0.12 at 4.2 K. 750 nm: 0.42 at 4.0 K and 0.107 at 4.5 K, so about 0.24 (log interpolation). The 750 nm value agrees with the quoted 0.25; the 1000 nm electrode is already below 0.25 at 4.0 K. The three quoted electrodes are not identified and need not be the plotted ones; if so, a fourth electrode lies well below the quoted range. Sec. 3.6 repeats '0.25 to 0.33, about 1 %'.

**Literature.** Not needed.

**Alternatives.** The three values may come from separate 4.2 K measurements of other electrodes, which the text does not say.

**Standard practice.** List each electrode's value with temperature (P-12, P-14).

**Strongest reading.** J_C at 4.2 K of this line is of order 0.1–0.3 MA/cm², depending on the electrode.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c
- **Would settle it:** The three I-V curves at 4.2 K with electrode labels.
- **Summary:** Fig. 5c gives about 0.24 and 0.12 MA/cm² at 4.2 K; the quoted 0.25–0.33 does not cover the second electrode.

### C-05: 30 % spread

**Claim (verbatim).** "The spread of about 30% between electrodes sets the margin used in Section 3.6." (Sec. 3.4)

**Internal evidence.** Fig. 5b: at 2.2 K (1e13) 0.68 vs 0.31 MA/cm² (2.2×); at 8.3 K (5e11) about 0.10 vs 0.026 (about 4×). Fig. 5c: 1.8× at 4.0 K (1e12). Sec. 3.6 quotes a factor 1.9 from the fit, not 30 %. Near Tc a small temperature shift produces large ratios, but the 2 K-range difference remains.

**Literature.** Not needed.

**Alternatives.** Width-dependent behaviour or different Tc per electrode.

**Standard practice.** Report the spread at each condition (P-18).

**Strongest reading.** Electrodes agree to 30 % in some conditions, not generally.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5b; paper: Fig. 5c; paper: Sec. 3.6
- **Would settle it:** Spread tabulated at each fluence and temperature.
- **Summary:** Fig. 5 shows electrode-to-electrode differences of 2 to 4 times, and Sec. 3.6 uses no 30 % margin.

### C-06: 2 K comparison

**Claim (verbatim).** "At this highest fluence, JC at 2 K is approximately two orders of magnitude below that of the unimplanted film, although TC is reduced by only about 60%." (Sec. 3.4)

**Internal evidence.** Lines: about 0.37 (1000 nm) and, extrapolating, 0.7 (750 nm) MA/cm² near 2 K; against the assumed 30 this is 40–80 times. Tc: (9 − 3.8)/9 ≈ 58 %.

**Literature.** [27] value is not a film measurement here [C-002].

**Alternatives.** See C-01.

**Standard practice.** P-21.

**Strongest reading.** J_C falls proportionally more than Tc, by a factor of order 50 if the film carries about 30 MA/cm².

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; C-002
- **Would settle it:** Measured film J_C.
- **Summary:** The unimplanted J_C is assumed, not measured, and the two widths differ twofold.

### C-07: Where supercurrent vanishes

**Claim (verbatim).** "the fluence at which the supercurrent vanishes at 4.2 K lies between 1 × 10¹² and 5 × 10¹² ions/cm" (Sec. 3.4)

**Internal evidence.** Figs. 4c, 5c: Tc about 3.5 K at 5e12 and 5.5 K at 1e12. The same page gives a 4.2 K supercurrent at 5e12 for Exp. 1. The sentence does not name the film.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** P-12.

**Strongest reading.** Holds for the 100 nm film written by repeated scans.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.4; paper: Fig. 5b
- **Would settle it:** Name the film in the sentence.
- **Summary:** True of the 100 nm film only; the Exp. 1 200 nm line at 5e12 carries 0.08 MA/cm² at 4.2 K.

### C-08: Electrode switches first

**Check.** The 4.5e17 curves span 5.5–6.5 K only (Fig. 5c). This means the recommended implant has no J_C measurement at 4.2 K (see E-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5c
- **Summary:** The 4.5e17 curves in Fig. 5c stop at 5.5 K.

## Group C summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-08
- Registry changes made in this phase: none
