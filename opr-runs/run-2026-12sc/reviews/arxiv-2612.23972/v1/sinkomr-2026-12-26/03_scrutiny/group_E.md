# Group E: Decoy-state bounds and models

### E-01: Form of the visibility bound

**Check.** Eq. 5 follows from bounding numerator from above and denominator from below. Decoy estimation of Fock-input probabilities with phase-randomized states is established [C-001, C-007], provided the yields do not depend on the intensity setting and the states are phase randomized (see B-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 4, 5; C-001; C-007
- **Summary:** The inequality follows, and the decoy construction is established.

### E-02: Decoy-bounded visibility

**Claim (verbatim).** "also shows a significant improvement in the estimated visibility from 77.7% for simple threshold to 90.9% for PNR selected detections." (Abstract, p. 1; Fig. 4b)

**Internal evidence.** 1 − 0.10020/0.44841 = 77.7 % and 1 − 0.04081/0.44943 = 90.9 %. The far bounds agree (0.448, 0.449), so the difference is the dip upper bound, 0.100 against 0.041. The decoy intensities v and w, the gains and the photon-number statistics used are not in the main text, and no uncertainty is given. The yields of 0.45 are hard to reconcile with μ defined before 50 km of fibre (B-02).

**Literature.** Decoy bounding with weak coherent states can give tight bounds; Aragoneses et al. obtained a visibility of at least 0.995 with threshold detectors [C-001]. Finite counts enter such bounds through confidence intervals [C-009].

**Alternatives.** A tighter bound is not a more indistinguishable pair: both analyses bound the same interference. Vetoing multi-photon events at each delay can legitimately tighten the upper bound, unlike the far-normalized dip of D-02. Statistical fluctuations in the gains could move either bound by an unknown amount.

**Standard practice.** Intensities, gains and uncertainties are normally tabulated (P-20).

**Strongest reading.** Applied to the data as the authors did, PNR selection gives a tighter upper bound on the dip yield and so a higher lower bound on V11. The abstract's wording, 'estimated visibility', should read 'lower bound'.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, §3 pp. 8–9; C-001; C-009
- **Would settle it:** S3: v and w, the nine gains with counts at each delay, the photon statistics used, and the bounds with finite-count uncertainties.
- **Summary:** The table arithmetic is right, but these are lower bounds without uncertainties from unreported intensities and gains.

### E-03: Model against decoy bounds

**Claim (verbatim).** "The solid curves in Figure 4(a) represent the results of the theoretical model showing good agreement with the experimentally extracted data." (§3, p. 8, Fig. 4)

**Internal evidence.** Fig. 4a curves follow the markers closely over the scan. At the dip the table gives 0.106 against 0.100 (threshold) and 0.051 against 0.041 (PNR), differences of 6 % and 25 %.

**Literature.** Not a literature question.

**Alternatives.** Without uncertainties it cannot be said whether the PNR difference is noise.

**Standard practice.** Residuals would show it.

**Strongest reading.** Good agreement in shape and in the threshold dip value; less so for the PNR dip value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a,b
- **Would settle it:** Residuals with uncertainties and a statement of which model parameters were fitted.
- **Summary:** The curves follow the data in shape, but the PNR dip value differs by about a quarter.

### E-04: Which bound tightens

**Claim (verbatim).** "These results clearly point to PNR selection providing a tighter lower bound on the single-photon coincidence yield and hence on the visibility metric when combined with decoy-state transmission." (§3, p. 9)

**Internal evidence.** Fig. 4b: the far lower bound hardly changes (0.44841 to 0.44943); the dip upper bound falls from 0.10020 to 0.04081.

**Literature.** Not a literature question.

**Alternatives.** None needed.

**Standard practice.** Wording only.

**Strongest reading.** PNR selection gives a tighter upper bound on the dip yield and hence a tighter lower bound on the visibility.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** Correcting the wording to 'upper bound on the dip yield'.
- **Summary:** What tightens is the upper bound on the dip yield, not a lower bound on the yield.

### E-05: Validation by models

**Claim (verbatim).** "The experimental findings are validated using detailed theoretical models." (Abstract, p. 1)

**Internal evidence.** Fig. 2d's model follows the measured HIGH fraction near the dip and lies above it by up to about 0.02 on the shoulders; Fig. 4a agrees in shape. The model is only described in words in the main text.

**Literature.** Not a literature question.

**Alternatives.** Fitted parameters could produce the agreement; the text does not say which were fitted. Note that a model that reproduces f_HIGH through overlapping electrical pulses supports the detector-pile-up reading of D-01 rather than an improvement in interference.

**Standard practice.** Equations, parameters and code are needed (P-2).

**Strongest reading.** The paper shows model curves close to the data.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d, Fig. 4a, §3 pp. 5–8
- **Would settle it:** S4 with the model equations, parameter values, how each was obtained, and code.
- **Summary:** Curves are shown, but the model and its parameters are in the missing supplement.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
