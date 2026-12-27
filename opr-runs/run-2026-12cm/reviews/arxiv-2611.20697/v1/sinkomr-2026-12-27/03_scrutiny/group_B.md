# Group B: Kerr observations at low temperature

### B-01: Huge nonmonotonic transient

**Claim (verbatim).** "The MOKE response exhibits unexpected and huge nonmonotonic transient behavior across the metamagnetic phase transition." (Abstract, p. 1; Fig. 2)

**Internal evidence.** The down-sweep structure at 14-19 T swings from about +17 to -10 mrad (Fig. 2c), against a FRM-state level near -1 mrad. It is visible in the unsubtracted signal (Fig. S2c), so the background fit does not create it. Fig. S4 shows it in two positive pulses and, with sign reversed, in two negative pulses.

**Literature.** No earlier report on this compound was found in the sources read.

**Alternatives.** Background subtraction: excluded (linear). Dependence on field value or dH/dt alone: disfavoured, since a 22-T pulse crosses 14-19 T without it (Fig. S5). Motion of sample or probe triggered by the transition: the 22-T control does not test it, because nothing is triggered there; Vm has small bumps at the same fields (Fig. S3). A change in the probe's Faraday background would also be odd in field, so the polarity reversal does not exclude it, but +17 mrad at 16 T would need the slope to change by about 1 mrad/T, three times its whole value of 0.33 mrad/T. No time resolution is stated; the cited setup paper used 13 µs [C-001], well below the sub-millisecond structure.

**Standard practice.** A non-magnetic or blank reference and a stated time resolution would be normal (P-9); they are not needed to establish that the signal is there.

**Strongest reading.** As written, as an observation of the measured signal.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2, Fig. S2c, Fig. S4, Fig. S5
- **Summary:** Seen in raw data, repeated in four datasets and both field polarities, absent below the transition field.

### B-02: Up-sweep hump

**Check.** Fig. 2c gives a peak of about +2.8 ± 0.3 mrad near 35 T and a level of about -1 mrad above 37 T; negative-polarity data mirror it (Fig. S4a).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c, Fig. S4
- **Summary:** Read from Fig. 2c as +2.8 ± 0.3 mrad near 35 T, repeated in other shots.

### B-03: FRM-state Kerr angle from net moment

**Claim (verbatim).** "This difference is attributable to the finite net magnetic moment in the FRM phase" (p. 3)

**Internal evidence.** ∆θK is about -1.1 mrad just above the transition and about -0.7 mrad at 60 T (Fig. 2c), while M rises from about 1.2 µB/f.u. just above 38 T to about 4.7 µB/f.u. at 56 T (Fig. 2d). A response set by the net moment would grow about fourfold.

**Literature.** In a ferrimagnet with two inequivalent magnetic sites the Kerr signal can follow the sites unequally and need not follow the net moment [C-004].

**Alternatives.** Sublattice-selective optical response; a sample contribution proportional to H removed with the background (Sec. S2 allows a small one).

**Standard practice.** Separate the sites spectrally.

**Strongest reading.** The offset is a property of the FRM state, whose order breaks time-reversal symmetry.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. 2d
- **Would settle it:** Kerr spectra in the FRM state as a function of field, compared with M on the same spot and pulse.
- **Summary:** The offset belongs to the FRM state, but it stays near -1 mrad while the net moment grows about fourfold.

### B-04: Down-sweep spikes

**Check.** The inset of Fig. 2c shows several sign changes between about 14.3 and 18.8 T; Fig. S4b repeats them in a second shot.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c, Fig. S4b
- **Summary:** Plainly visible and repeated between shots.

### B-05: Absent without reaching FRM

**Claim (verbatim).** "these anomalies are absent in field sweeps that do not reach the FRM phase" (p. 3; Sec. S5, Fig. S5)

**Internal evidence.** Fig. S5 overlays 22-T and 60-T pulses at 4.2 K, 550 µW: the 22-T trace stays near zero. This is one polarity, one temperature, one shot, and at 14-19 T its sweep rate differs from the 60-T pulse.

**Literature.** Not applicable.

**Alternatives.** Field-value artefacts are excluded by this; transition-triggered artefacts are not addressed by it.

**Standard practice.** This is the right control.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S5
- **Summary:** A 22-T pulse on the same spot gives no anomaly on either sweep.

### B-06: Low-temperature reproducibility

**Claim (verbatim).** "At low temperatures, MOKE profiles are highly reproducible in detail" (Abstract; Sec. S4, Fig. S4)

**Internal evidence.** Fig. S4b (4.7 and 4.8 K, 430 µW) repeats each lobe with a shift near 0.3 T; Fig. S4a (4.2 K, 250 and 550 µW) shows the same main structure with lobes that differ by a few mrad. All are from one spot on one crystal; the time between shots is not stated.

**Literature.** Not applicable.

**Alternatives.** A reproducible artefact would also repeat; reproducibility bears on stochasticity, not origin.

**Standard practice.** A second spot would test whether the fine structure is local (P-13); optional for this claim.

**Strongest reading.** As written, for one spot.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S4a, Fig. S4b
- **Summary:** Pairs of pulses in each polarity agree in shape, with field shifts of a few tenths of a tesla.

### B-07: Data reflect intrinsic properties

**Claim (verbatim).** "the possible heating effect is rather minute, showing that the data in this paper reflect the intrinsic properties of Fe2Mo3O8." (Sec. S4, p. S3)

**Internal evidence.** 250 and 550 µW give similar traces with small field shifts, consistent with slight heating [C-005].

**Literature.** Ref. [14] reports temperature-dependent transition fields [C-005].

**Alternatives.** Surface condition at the spot, strain from mounting between ferrules, and motion at the transition do not depend on optical power.

**Standard practice.** A second spot or a second crystal.

**Strongest reading.** Optical heating does not produce the anomalies.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4a
- **Would settle it:** Repeat on a second spot and a second crystal, with a reference sample in the same fixture.
- **Summary:** The power comparison bounds optical heating, not other extrinsic effects.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-04, B-06
- Registry changes made in this phase: none
