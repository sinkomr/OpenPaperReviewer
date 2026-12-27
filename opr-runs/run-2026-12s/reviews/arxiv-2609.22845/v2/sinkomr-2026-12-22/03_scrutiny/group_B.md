# Group B: ODMR and PL

### B-01: ODMR seen only for Ti and Al (Fig. 1)

**Check.** Fig. 1 shows peaks of about 0.13 % at 70 MHz for Ti and Al and none for Pd and Ni. The statement is about those four 100 nm samples. Fig. S7 and S8 show a clear resonance for Pd at 20 nm, so it does not extend to the metals in general (see B-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1
- **Summary:** True of the four 100 nm, higher-density samples of Fig. 1; the 20 nm Pd sample does show ODMR.

### B-02: Linewidths of Ti and Al

**Claim (verbatim).** "The ODMR linewidths are comparable for the two samples, with only a marginal broadening for Ti relative to Al" (Results, p. 2; Table I; Fig. 1G)

**Internal evidence.** Table I and Fig. 1G give 18.3 MHz (Ti) and 17.7 MHz (Al). Fig. S8 gives 19.2 MHz (IITi100) and 18.5 MHz (IIAl100), apparently the same samples. The offsets (0.9 and 0.8 MHz) are several times the error bars of Fig. 1G (about 0.1 MHz).

**Alternatives.** A different fit model or a repeat run; the paper states neither.

**Strongest reading.** The two widths differ by less than 1 MHz in both analyses.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; Fig. S8
- **Would settle it:** One stated fit model and one value per sample.
- **Summary:** Comparability holds, but Fig. S8 and Table I give different widths for the 100 nm samples.

### B-03: Ordering of integrated PL

**Check.** Fig. 1E reads Al 0.27, Ti 0.11, Pd 0.035, Ni below about 0.005 (±0.005). One sample per metal, backside collection, so metal reflectivity and sample-to-sample variation are not separated. The ordering as measured is shown; it is not a general property of the metals (B-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1E
- **Summary:** The ordering is visible for these four samples (0.27, 0.11, 0.035, about 0 mV).

### B-04: Ni fully suppresses the spin-optical response

**Claim (verbatim).** "the Ni contact sample shows neither a measurable PL nor an ODMR signal, resulting only in a noise-limited spectrum, indicating that the spin-dependent optical response is fully suppressed." (Results, p. 2; Fig. 1D, F)

**Internal evidence.** The Ni PL is near zero (Fig. 1E). The Ni ODMR trace (Fig. 1D) has excursions of ±0.1 to ±0.2 %, while the Ti and Al resonances are about 0.13 %. A resonance of normal contrast could not be seen reliably in that trace. This follows from normalising by a near-zero PL.

**Literature.** None needed.

**Alternatives.** Lower excitation or collection through the Ni stack, non-radiative transfer to the metal, or charge-state conversion would all remove PL and so ODMR. No measurement separates them.

**Authors' best reply.** With no PL there is no usable spin-dependent signal either. That holds for the signal, but says nothing about the spin properties, which p. 4 infers are strongly affected.

**Standard practice.** A non-detection needs a stated upper limit (P-5).

**Strongest reading.** The Ni-contacted sample of Fig. 1 gives no measurable VSi PL; whether any remaining emission has ODMR contrast is unknown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1D; Fig. S7
- **Would settle it:** An upper limit on ODMR amplitude in absolute volts, compared with the Al or Ti signal amplitude.
- **Summary:** The loss of PL is shown; the ODMR noise is larger than the expected resonance, so ODMR suppression is not tested.

### B-05: Pd keeps weak PL, no ODMR

**Check.** Fig. 1C noise is about ±0.02 %, well below the 0.13 % seen for Ti and Al, so the non-detection is informative for this sample. Fig. S7 shows the 20 nm Pd sample does have a resonance, which the main text does not mention.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1C
- **Summary:** Shown for the 100 nm Pd sample; noise about ±0.02 % against an expected 0.13 %.

### B-06: Ni samples across the series

**Check.** Fig. S7 shows no resolved ODMR peak in any of the four Ni samples and near-zero PL in three; INi20 keeps about 0.02 mV. The same is true of ITi20, IITi20 and IPd20, so the statement does not single out Ni.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S7
- **Summary:** All four Ni samples show little or no signal, as do several samples with other metals.

### B-07: Ni intrinsically perturbs the spin state

**Claim (verbatim).** "a widely used contact metal, nickel (Ni), intrinsically perturbs the defect spin state" (Abstract; the quenching half of the sentence is B-09)

**Internal evidence.** No spin resonance, coherence or lifetime is measured under Ni, so a perturbed VSi spin state is inferred, not observed. Loss of signal is not unique to Ni: IITi20 has near-zero PL and no ODMR although IITi100 resonates, and IIPd100 has no ODMR while IIPd20 does (Fig. S7).

**Literature.** VSi quartet ODMR in 4H-SiC persists in fields far above 2.5 mT [C-002].

**Alternatives.** Charge-state conversion, non-radiative transfer to the metal, optics of the contact stack, interface reaction or deposition damage. None is excluded by a control.

**Standard practice.** An intrinsic effect needs replicate devices and a control that varies magnetisation alone (P-4, P-9).

**Strongest reading.** LE-µSR shows a change in muonium behaviour under Ni (C-04); what it does to the VSi spin is not measured.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 1D; Fig. S7; C-002
- **Would settle it:** A non-magnetic contact of matched barrier height and optics, or the same Ni diode with its magnetisation changed, several devices each, with a spin-sensitive observable.
- **Summary:** No measurement under Ni observes the VSi spin state, and signal loss also occurs with non-magnetic metals.

### B-09: Ni quenches the quartet emission

**Claim (verbatim).** "quenches the characteristic emission from the spin-quartet channel of VSi" (Abstract)

**Internal evidence.** At 100 nm, PL under Ni is near zero against 0.11 to 0.27 mV for Ti and Al (Fig. 1E), and V1' CL under Ni is 1.6 to 4 times below Ti and Al in the top 0.5 µm (Fig. 3C). CL under Ni is, however, above the uncontacted reference at every depth, and IITi20 is nearly as dark as IINi20 (Fig. S7).

**Alternatives.** Charge state, transfer to the metal or collection optics; the Pd profile also lies far below Ti and Al.

**Strongest reading.** In the samples measured, VSi emission under Ni is much weaker than under Ti and Al contacts of 100 nm; an effect specific to Ni is not isolated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1E; Fig. 3C; Fig. S7
- **Would settle it:** Replicate devices with an uncontacted reference on the same piece.
- **Summary:** Emission under Ni is weaker than under 100 nm Ti and Al, not weaker than the bare surface in CL, and not specific to Ni.

### B-08: Al is the best contact for ODMR

**Claim (verbatim).** "Al is likely the most beneficial contact metal from an ODMR perspective" (Sec. S2.C, p. 18; Fig. S8)

**Internal evidence.** Fig. S8: Al 18.6 and 18.5 MHz, Pd 19.0 MHz, Ti 19.2 MHz, no uncertainties; Fig. 1G gives other values (B-02). Samples are not replicated and Pd is compared at another thickness.

**Strongest reading.** In these samples Al gave linewidths no larger than Ti or Pd.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S8; Fig. 1G
- **Would settle it:** Replicate devices with fit uncertainties.
- **Summary:** Width differences of 0.4 to 0.7 MHz have no uncertainties and rest on one sample each.

## Group B summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-07, B-09
- Registry changes made in this phase: none (B-07 split into B-07 and B-09 in Phase 7)
