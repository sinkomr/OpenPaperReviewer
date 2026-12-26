# Scrutiny: group F, Imported statements, context and conclusions

### F-01: THz lifetime value

**Claim (verbatim).** "recent terahertz experiments revealed the counterintuitive stabilization of a long-lived metastable magnetic state with an exceedingly long lifetime of 5 msec at the antiferromagnetic transition" (Abstract)

**Checks.** Ilyas et al. [C-001]: "lifetime of over 2.5 milliseconds"; tau_pump = 5 ms. The introduction's "order of a millisecond" is correct.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Change the value to about 2.5 ms.
- **Summary:** The cited work reports a lifetime of about 2.5 ms; 5 ms is the pump-pulse separation used to measure it.

### F-02: THz field value

**Claim (verbatim).** "Intense terahertz excitation on the order of 500 MV/cm generates a long-lived metastable magnetic state in FePS3" (Sec. I)

**Checks.** Ilyas et al. [C-001] give a peak field of about 300 kV/cm for the resonant source.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Correct the unit and value.
- **Summary:** The cited work used about 300 kV/cm (600 kV/cm off resonance), roughly a thousand times less.

### F-03: Temperature evolution unexplored

**Claim (verbatim).** "the systematic temperature evolution of this system remains unexplored." (Sec. I)

**Checks.** [C-002] appeared five days before this submission, so it is effectively concurrent work and may not have been seen. It should now be cited and the disagreement on g(T) discussed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** Cite and compare.
- **Summary:** A preprint posted 29 Oct 2026 reports the temperature evolution of the same avoided crossing, concluding that the coupling decreases.

### F-04: Alpha as coupling measure

**Claim (verbatim).** "has been widely used to measure the strength of magnon-phonon coupling previously24,25." (Sec. V)

**Checks.** Oh et al. [C-008] use alpha as the exchange-striction coupling and estimate it from pressure data. Ref. 25 was not opened.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008
- **Would settle it:** Independent uses of the same estimator.
- **Summary:** Ref. 24 uses an exchange-striction constant and a pressure-based estimate; "widely used" is not shown by the two citations given.

### F-05: Table 1 values

**Claim (verbatim).** "FePS3 has a relatively modest coupling constant of 11, whereas other vdW magnets such as MnPS3, NiI2, and FeI2 exhibit much larger values, even reaching as high as ~175 for FeI2." (Sec. V, Table 1)

**Checks.** The abstracts of the MnPS3 and FeI2 sources [C-009, C-010] report pressure dependence of TN, but not the lattice inputs. FeI2 changes TN 16-fold by 18 GPa, so a single alpha depends strongly on the pressure window.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1; C-009; C-010
- **Would settle it:** A supplement listing inputs, pressure ranges and uncertainties.
- **Summary:** Table 1 gives no d, pressure derivatives or derivation, so the values cannot be recomputed.

### F-06: Gigantic hybridization elsewhere

**Claim (verbatim).** "other vdW magnets with higher 𝛼 values are likely to host even more gigantic magnon-phonon hybridizations." (Sec. V)

**Checks.** The next sentence withdraws the quantitative link. No second material is measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V
- **Would settle it:** Measured g across materials plotted against alpha.
- **Summary:** The paper itself says exchange striction cannot be directly related to the measured g; hybridization also depends on detuning and selection rules.

### F-07: Conclusion wording

**Claim (verbatim).** "The magnon-phonon coupling strength detuning progressively decreases, driving the system toward resonance" (Conclusion)

**Checks.** Evidently a garbled sentence; the following sentence states the intended result.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Figs. 3b, 3c
- **Would settle it:** Delete "coupling strength".
- **Summary:** As written it says the coupling strength and detuning decrease; the data show a roughly constant coupling below 70 K.

## Group F summary

- Verdicts: 0 Supported, 1 Partially Supported, 1 Unsupported, 4 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-05
- Registry changes made in this phase: none
