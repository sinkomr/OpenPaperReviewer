# Phase 3: Group F: Significance

C-008 is the authors' own Zenodo dataset; recomputations below use its spreadsheets.

### F-01: Practical approach

**Claim (verbatim).** "establish Bayesian spin thermometry as a practical approach for ultracold-gas experiments." (Abstract, p. 1)

**Internal evidence.** Each probe shot uses a new bath and takes about 0.3-1.6 min; a 1 % posterior width needs about 100-300 shots (tens of minutes to hours), plus TOF every 50 shots for Nb. One TOF image in Fig. 9 is quoted at 579(5) nK. The adaptive protocol is biased by 14 % [C-008].

**Alternatives.** The method may still be useful where TOF fails (low density), which is not tested.

**Standard practice.** A demonstration in a regime where TOF is inadequate, or an accuracy budget (P-20, P-21).

**Strongest reading.** Bayesian spin thermometry works as a laboratory demonstration, calibrated with TOF atom numbers, with few-percent agreement for the non-adaptive protocols.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III B; paper: Sec. V A; paper: Fig. 9; C-008
- **Would settle it:** An accuracy budget and a comparison at low density where TOF degrades.
- **Summary:** Feasibility is shown; accuracy and cost against TOF are not established.

### F-02: Minimally destructive route

**Claim (verbatim).** "optimized single-atom quantum probes provide a minimally destructive and information-efficient route to thermometry in the ultracold regime." (Sec. IV, p. 16)

**Internal evidence.** Sec. V A: to end the interaction, "the 87Rb bath is removed from the trap using a resonant laser push-out pulse". Every one of the hundreds of measurements needs a new bath, and the likelihood needs TOF images. The bath-perturbation argument (one atom in 200 exchanges energy) is not an experimental demonstration of a non-destructive readout.

**Alternatives.** A species-selective extraction of the probes could leave the bath; it was not done.

**Standard practice.** Show the bath surviving a readout, or limit the claim to the principle (P-20).

**Strongest reading.** Each probe atom perturbs the bath weakly during the interaction; the readout used here destroys the bath.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. V A; paper: Sec. II C
- **Would settle it:** A sequence that reads out the probes and keeps the bath, with the bath temperature before and after.
- **Summary:** In this implementation the whole bath is pushed out in every shot.

## Group F summary

- Verdicts: 0 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
