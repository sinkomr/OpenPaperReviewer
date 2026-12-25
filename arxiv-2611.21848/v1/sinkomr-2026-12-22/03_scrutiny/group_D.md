# Phase 3: Group D, Transport and field response

### D-01: TC barely changed

**Claim (verbatim).** "the transition temperatures remain close to that of the unpatterned reference, showing that the fabrication and patterning processes did not produce a pronounced suppression of TC" (Sec. III.D, Fig. 5(a))

**Internal evidence.** TC = 12.7, 12.8, 12.6 K versus 12.865 K. The fitted curves flatten below the data above TC, so midpoints carry a model dependence; no uncertainty is given. The reference is on the same chip and passed through the same process.

**Literature.** An as-grown 5 nm film of the same growth study has TC 11.8 K [C-003], so these values show no gross damage, though thickness for HSQ11 is not stated.

**Alternatives.** Fit-form bias; thickness differences.

**Standard practice.** An unprocessed witness film (P-5).

**Strongest reading.** Perforation shifts TC by at most about 0.3 K relative to a co-processed strip.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a); Sec. II.C
- **Would settle it:** R(T) of an as-grown piece of the same film.
- **Summary:** Shows patterning changes TC by under 0.3 K; the reference saw the same processing, so fabrication itself is not tested.

### D-02: Higher normal resistance

**Check.** Ratios of 1.5–2.0 are of the order expected for removing most of the width across hole rows over part of the strip; the reference length is not stated, so no quantitative test is possible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5(a)
- **Summary:** 4.6–6.1 kΩ against 3.0 kΩ, the expected direction.

### D-03: Reduced switching current

**Check.** Calculation: (504 − 7×48) nm / 504 nm = 0.33; 0.33 × 135 µA = 45 µA, against 63, 44, 42 µA (positive branch, read ±3 µA). The 1.5× spread among identically designed devices is noted by the paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5(b)
- **Summary:** The width fraction predicts about 45 µA, close to 42–63 µA.

### D-04: Matching field value

**Check.** Calculation: Φ0/a² = 2.068e-15 Wb / (7.0e-8 m)² = 0.4220 T, i.e. 4220 Oe.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1)
- **Summary:** Recomputed.

### D-05: Resistance minima at matching fields

**Claim (verbatim).** "resistance minima at multiple values of H0 , visible up to H/H0 = 5 for T =11 K" (Sec. III.D, Fig. 6(a); Abstract)

**Internal evidence.** I extracted the plotted points and calibrated on the figure grid lines: minima fall at H/H0 = 0, ±1, ±2, ±3 and ±4 within 0.03 at 11–11.5 K, symmetric in field. Features near ±5 are weak shoulders.

**Literature.** Matching minima in NbN antidot films are established [C-001, C-004].

**Alternatives.** A field-calibration error would displace the minima from integers; they are not displaced. A periodic artefact unrelated to the lattice would not land at Φ0/a².

**Standard practice.** No unpatterned strip is swept in field (P-5); the period itself is a sufficient discriminator here.

**Strongest reading.** Periodic minima set by the 70 nm lattice.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6(a)
- **Summary:** Minima sit at integer H/H0 within 0.03 in the plotted data.

### D-06: Pinning as the cause of the minima

**Claim (verbatim).** "The observation of multiple matching fields provides evidence of commensurate vortex pinning by the periodic hole array in the NbN nanowire." (Sec. III.D; Abstract ("consistent with enhanced vortex pinning"))

**Internal evidence.** The minima are measured at 11–11.75 K, close to TC = 12.2 K, with 22 nm subwires.

**Literature.** Both commensurate pinning and Little-Parks-type interference give resistance minima at integer matching fields; Kumar et al. tested the two in disordered NbN hole arrays and concluded pinning dominates there [C-004]. The paper cites neither that test nor the alternative.

**Alternatives.** Order-of-magnitude estimate (assumes a thin-wire ring of radius R = a/√π = 39.5 nm and ξ0 = 4–6 nm, both assumptions): ΔTC = TC (ξ0/R)²/4 = 30–70 mK, scaling as ξ0². From Fig. 6(a), half-integer excess resistance corresponds to a temperature shift of about 0.08–0.2 K (after removing an apparent 0.1 kΩ baseline; reading dependent). So interference could supply an appreciable part; flux-flow and pinning likely supply the rest.

**Standard practice.** Separate by critical current at T well below TC, or by the temperature dependence of the amplitude (P-19).

**Strongest reading.** Lattice-commensurate oscillations are established; that they arise from pinning is plausible and supported by analogy with [C-004], but not separated by these data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a); C-004
- **Would settle it:** Critical-current or low-drive dynamic response versus field well below TC, or oscillation amplitude versus T compared with a Little-Parks model.
- **Summary:** The periodicity is shown, but a Little-Parks-type TC oscillation, which could supply part of the effect, is not considered or excluded.

### D-07: Isw oscillates with period H0

**Check.** Detrended data for |H/H0| ≤ 3 give a peak at 1.05–1.1 cycles per H0 (resolution about ±0.17), amplitude 0.6–0.7 µA (about 1.3%), present in both polarities. I+(H) and I−(−H) agree to 0.34 µA rms, so the structure is reproducible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(b)
- **Summary:** A periodogram of the plotted data peaks at 0.9–0.95 H0 with about 0.7 µA amplitude.

### D-08: Isw oscillations and pinning

**Claim (verbatim).** "switching-current oscillations at magnetic fields set by the hole-array pitch, consistent with enhanced vortex pinning when the vortex configuration matches the patterned lattice" (Abstract; Sec. III.D, Fig. 6(b))

**Internal evidence.** In the plotted data Isw at H = 0 is about 50.5 µA in both polarities and about 52.2 µA at H/H0 = ±0.5: a dip of nearly 2 µA, against point standard deviations of roughly 0.5 µA. Near ±1 to ±3 the structure is much shallower and less regular, with dips often just below the integer. Folding the detrended |H/H0| ≤ 3 data on period 1 puts the lowest bins at fractional field 0 to ±0.125 and the highest away from integers. The fitted maxima lie at fraction 0.3–0.7, differing between polarities in the mirror-symmetric way expected for I+(H) = I−(−H). The dips are visible by eye at H = 0 in Fig. 6(b). Headline flag: not set. The abstract's headline, matching effects set by the lattice with a pinning reading, is carried by the resistance data (D-05, D-06); this claim is the second, supporting strand for it.

**Literature.** Matching-enhanced pinning shows as critical-current maxima at matching fields [C-004].

**Alternatives.** A field offset would move both this and Fig. 6(a), but the resistance minima sit at integers. The self-field of 50 µA in a 500 nm strip is of order 1 Oe, far too small to shift the phase. Edge-barrier entry or current redistribution in the network might shape the curve; neither is analysed.

**Standard practice.** Show Isw on an expanded scale with matching fields marked and fit the phase (P-18).

**Strongest reading.** Isw is weakly modulated with a period near H0. Its phase does not support pinning enhancement at matching; the pinning statement rests, if at all, on resistance (D-06).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(b); C-004
- **Would settle it:** Repeat Isw(H) with fine field steps and several sweeps, on more than one device, and report where the maxima fall.
- **Summary:** Isw has local minima at or near matching fields, including H = 0, not the maxima that enhanced pinning would give.

### D-09: Isw at 3H0

**Check.** Both read about 50.5 µA. Note that H = 0 is itself a local minimum (D-08), so this comparison understates the modest overall decline.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6(b)
- **Summary:** About 50.5 µA at both.

### D-10: Lattice controls field dependence

**Claim (verbatim).** "the observed vortex commensurability effects demonstrate that the periodic hole array controls the magnetic-field dependence of superconducting transport, with a characteristic field scale set by the nanoscale lattice pitch" (Sec. IV)

**Internal evidence.** The resistance period is Φ0/a² to a few percent (D-05); Isw shows a weaker period near H0 (D-07).

**Literature.** Consistent with [C-001, C-004].

**Alternatives.** Mechanism (pinning or interference) does not affect this statement, since both are set by the lattice.

**Standard practice.** One device; replication would be good (P-15).

**Strongest reading.** The lattice sets the field scale of the transport oscillations.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6(a)
- **Summary:** The period of the resistance oscillations equals Φ0/a².

## Group D summary

- Verdicts: 7 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-07
- Registry changes made in this phase: none
