# Group D: Tuning and noise

### D-01: No array size, timing breakdown or tuned-array result is given

**Claim (verbatim).** "A set of automated scripts has been developed for picoMUX to tune a full array in under a minute." (Sec. 4.2, p. 6)

**Check.** The only test setup is a 4 K cryostat without TESs; the number of columns and rows tuned is not stated, so 'full array' has no referent. (Checklist: P-2, P-8.)

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4.2
- **Would settle it:** State the rows and columns tuned and the time taken.
- **Summary:** No array size, timing breakdown or tuned-array result is given.

### D-02: One SQ1 curve shows an SSA-locked sweep works

**Claim (verbatim).** "The presented SQ1 tuning plot therefore not only demonstrates that picoMUX can tune a TDM array of SQUIDs, but also the ability to multiplex and run the required concurrent FLLs." (Sec. 4.2, p. 7)

**Check.** Fig. 4 left shows clean periodic V-phi curves (period about 22 uA) for one SQ1 at nine biases with the FLL on the SSA: the column module can ramp, lock and record. A single-SQ1 curve looks the same whether or not other rows were visited. The text says all SQ1s were swept by multiplexing over all rows, with parameters similar to array readout, and presents the plot as taken that way; that is the authors' strongest reply. It gives no row count, dwell or second row's curve, so a reader cannot check it from the figure. Alternative: single-row or slow operation; nothing shown excludes it. (Checklist: P-8, P-9.)

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4, Sec. 4.2
- **Would settle it:** V-phi curves from several rows taken in one multiplexed sweep, with the row count and dwell stated.
- **Summary:** One SQ1 curve shows an SSA-locked sweep works; it does not show multiplexing.

### D-03: No expected value for the device is stated, so the agreement cannot be

**Claim (verbatim).** "The baseline SSA power spectrum shows performance roughly in line with the expectation for this device." (Sec. 4.2, p. 7)

**Check.** The SSA-biased trace reads about 3 nV/rtHz at 0.3-1 kHz. The paper gives no SSA noise specification, transimpedance, amplifier noise figure or reference for 'the expectation'. The data may well be in line; it has not been shown. (Checklist: P-2, P-10.)

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4 right, Sec. 4.2
- **Would settle it:** State the expected SSA-plus-amplifier noise and its source, and overlay it on Fig. 4.
- **Summary:** No expected value for the device is stated, so the agreement cannot be checked.

### D-04: The plotted SSA trace is about three times the white level at 10 Hz

**Claim (verbatim).** "The 1/f knee at around 10 Hz is in line with the expectations for the amplifiers used in the frontend." (Sec. 4.2, p. 7)

**Check.** Read from a 600 dpi crop: SSA-biased ASD about 24 nV/rtHz at 1 Hz, 9.2 at 10 Hz, 3.8 at 100 Hz, 2.9-3.1 above 300 Hz. The knee (1/f power equal to white power) is where ASD = sqrt(2) x white, 4.0-4.4 nV/rtHz, crossed between about 40 and 80 Hz. At 10 Hz the 1/f power is (9.2/3)^2 - 1 = 8 times the white power. The floor keeps falling slowly, so 'white' is not sharply defined; even taking it as the 100 Hz value (3.8 nV/rtHz) puts the knee above 30 Hz. Reading errors of 10 % do not move the knee near 10 Hz. A different knee definition would have to be stated. The amplifier expectation is also not quoted. (Checklist: P-6, P-7.)

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4 right
- **Would settle it:** Fit white plus 1/f^alpha to the SSA spectrum, quote the knee, and compare with the amplifier datasheet corner.
- **Summary:** The plotted SSA trace is about three times the white level at 10 Hz; the knee is near 40-80 Hz.

### D-05: The SSA trace bounds electronics noise

**Claim (verbatim).** "The clean SSA-biased power spectrum suggests that the additional RF sensitivity observed when the SQ1 is biased is specific to the test cryostat and lab environment rather than intrinsic to the picoMUX system." (Sec. 4.2, p. 7)

**Check.** Established: with only the SSA biased the chain's continuum is about 3 nV/rtHz, so the excess enters with the SQ1. Not established: that it is RF from the room. The SQ1-biased continuum is raised smoothly by about a factor of 3 as well as in lines; alternatives include SQUID noise at 4 K, glitch residue and flux noise. The wording 'suggests' hedges, hence Minor. The Johnson current of a 100 ohm resistor at 4 K, sqrt(4kT/R) = 1.5 pA/rtHz, is too small to explain it. (Checklist: P-3.)

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 right
- **Would settle it:** Repeat in a shielded setup, or with improved grounding, and see whether the continuum falls.
- **Summary:** The SSA trace bounds electronics noise; the origin of the SQ1-biased excess is not tested.

### D-06: No reference, value or data for the NIST tests is given

**Claim (verbatim).** "similar tests at elevated temperature performed at NIST show that the measured performance is not inconsistent with expectations." (Sec. 4.2, p. 7)

**Check.** A reader cannot check temperature, device or noise level of the comparison. (Checklist: P-5.)

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4.2
- **Would settle it:** Cite the NIST measurement and give its value beside the measured one.
- **Summary:** No reference, value or data for the NIST tests is given.

### D-07: Holds for the floor above about 100 Hz

**Claim (verbatim).** "the noise measurements show that the √Nrow noise penalty would still allow for multiplexing tens of rows before the aliased SQUID noise exceeded the intrinsic TES noise." (Sec. 4.2, p. 7)

**Check.** Reference level 100 pA/rtHz x 4 x Z_SSA = 50 nV/rtHz (Z_SSA = 125 ohm implied, not stated). Allowed rows about (50/e_n)^2 for the sqrt(N) penalty (C-001). SQ1-biased e_n: 10-11 nV at 100-200 Hz gives 21-25 rows; 27 nV at 10 Hz gives about 3; 75 nV at 1 Hz gives less than 1. The paper's reply is in the claim and the next sentence: it speaks of aliased noise, and says aliasing raises the white level but not the 1/f part. That answers the low-frequency numbers as a limit on N, and the paper states the 4 K and interference limits on the SQ1 floor, so this is a caveat (Minor). What remains: the low-frequency excess already exceeds the TES reference with one row, its origin is untested (D-05), and sample rate and filtering are not stated, so the pre-aliasing level cannot be checked. Narrower statement: the floor above about 100 Hz leaves room for about 20 rows or more. (Checklist: P-10.)

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 right, Sec. 4.2; C-001
- **Would settle it:** Noise measured with tens of rows multiplexed, referred to TES current, across the science band.
- **Summary:** The floor above about 100 Hz allows about 20 rows; the low-frequency excess already exceeds the 50 nV reference, and processing inputs are not stated.

### D-08: Floor levels are modest, but expectations are not quantified and the q

**Claim (verbatim).** "Preliminary noise measurements are consistent with expectations" (Abstract)

**Check.** What the data show: a single-row, open-loop SSA floor of about 3 nV/rtHz and an SQ1-biased continuum of about 10 nV/rtHz near 100 Hz, far below the 50 nV/rtHz TES reference there. What is missing: any numerical expectation for SSA or SQ1 at 4 K (D-03, D-06), and the one checkable figure, a 10 Hz knee, does not match the plot (D-04). Glitch removal (P-4) has no criterion or removed fraction. The paper itself calls the results preliminary and not comparable to the design specification; the claim of consistency goes beyond that caveat. (Checklist: P-2, P-4, P-10.)

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: abstract, Sec. 4.2, Fig. 4
- **Would settle it:** A stated noise model with numbers, overlaid on the spectra.
- **Summary:** Floor levels are modest, but expectations are not quantified and the quoted knee disagrees with the plot.

### D-09: True only for a single-row, open-loop floor

**Claim (verbatim).** "show no evidence that the novel architecture introduces excess noise." (Abstract)

**Check.** The SSA-biased floor bounds electronics plus SSA noise at about 3 nV/rtHz above 100 Hz. But there is no comparison with another warm readout on the same cold hardware (P-3), no closed-loop spectrum and no multi-row spectrum. The authors can reply that the claim is worded cautiously and that the SSA floor, taken with the PIO-timed chain, shows no large excess; the text and caption also say the data are single-row. But risks tied to switching (row-change transients, pickup during row changes) appear only when rows switch, and jitter effects under a closed loop are not tested, so the absence of evidence is weak. The abstract does not carry the single-row limit. (Checklist: P-3, P-9, P-10.)

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 right, Sec. 4.2
- **Would settle it:** Closed-loop multiplexed noise compared with the MCE on the same column at the same dwell and row count.
- **Summary:** True only for a single-row, open-loop floor; multiplexed noise, where the new digital timing acts, is not tested.

### D-10: Standard aliasing argument: the floor rises and the low-frequency exce

**Claim (verbatim).** "since multiplexing increases the noise floor by aliasing, the 1/f character of the noise will remain the same while the white noise level increases, resulting in an apparent reduction of the 1/f knee." (Sec. 4.2, p. 7)

**Check.** Wideband noise folds into the band and raises the floor about sqrt(N) (C-001); noise already below the Nyquist frequency is not multiplied. This assumes the 1/f noise is not itself modulated by switching. (Checklist: P-10.)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Standard aliasing argument: the floor rises and the low-frequency excess is unchanged.

### D-11: Easy recompilation is plausible

**Claim (verbatim).** "picoMUX’s architecture is uniquely well suited to attempt new feedback schemes, as the servo loop is written in pure C and can be recompiled and flashed in a few seconds." (Sec. 4.2, pp. 7-8)

**Check.** A C servo loop that rebuilds in seconds is a reasonable practical advantage. 'Uniquely' requires a comparison that is not made. The abstract of ref. [11] (C-006) says its modulation method needs only minor firmware modifications to existing TDM systems. (Checklist: P-5.)

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.2; C-006
- **Would settle it:** Say 'well suited', or compare the effort on both platforms.
- **Summary:** Easy recompilation is plausible; uniqueness is not shown, and the cited scheme needed only minor firmware changes to existing TDM systems.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
