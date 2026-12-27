# Group C: Defects

### C-01: Gap fully open at each vacancy, ZBC lowest there

**Claim (verbatim).** "At each vacancy, the gap remains fully open and the zero-bias conductance is lowest along the line." (p. 2)

**Internal evidence.** Fig. 2(f) (11 spectra, 20 nS offsets, ≈ 0.75 nm apart, so the vacancies are ≈ 7.5 nm apart in Fig. 2(c)) shows the same flat-bottomed gap at both vacancy positions (bottom and top traces) as between them. Reading the traces, the zero-bias value is ≈ 4 nS at the left vacancy and ≈ 5 nS at intermediate positions, against ≈ 105 nS at −1 mV, so "lowest along the line" is a small difference that the figure does show at the left vacancy; there is no sign of in-gap peaks at either vacancy. Coherence peaks remain at the same bias.

**Literature.** [C-001] reports no in-gap states at an Sb vacancy and other nonmagnetic defects in CsV3Sb5; the present result agrees, at lower temperature. For sign-preserving pairing, nonmagnetic scatterers are not expected to create in-gap states, whereas for sign-changing gaps they can [C-001].

**Alternatives.** If the defect were magnetic, in-gap states would be expected; their absence is consistent with a nonmagnetic defect. A tip-height change over the dark depression (setpoint at −1 mV, 100 pA) renormalizes the whole spectrum but not its shape.

**Standard practice.** Two vacancies on one line; more defects and a statistical statement would be stronger (P-20), but the observation as written concerns these vacancies.

**Strongest reading.** At the two isolated defects measured, the gap stays open with no in-gap states and no increase of zero-bias conductance.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(c,f); C-001

### C-02: Peak energy 0.26–0.30 meV and +10% height

**Check.** In Fig. 2(f) the peak positions vary little along the line and the vacancy traces have somewhat taller peaks relative to the −1 mV background (≈ 1.45 vs ≈ 1.38 for a neighbouring trace), consistent with "about 10%". Values are read from text; no plot of peak energy vs position is given (P-29). Routine.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-03: Shoulder falls about fivefold, confined within ≈ 1 nm

**Claim (verbatim).** "The normalized amplitude falls about fivefold, from about 2–4% away from the vacancies to below 1% at the vacancies. This suppression is confined to within approximately 1 nm of each vacancy." (p. 2)

**Internal evidence.** The shoulder amplitudes are not plotted against position; the reader has only the 11 traces of Fig. 2(f). In those traces the shoulder near ±0.47 mV is visibly weaker in the two vacancy traces than in the intermediate ones, consistent with the stated suppression. The spatial extent is limited by sampling: with ≈ 0.75 nm spacing, "within approximately 1 nm" means the effect is seen at the vacancy point only, i.e. the extent is at or below the sampling interval, and is not resolved.

**Literature.** None needed.

**Alternatives.** The shoulder amplitude is computed relative to dI/dV at −1 mV; a local change of the background slope at a vacancy could change the extracted excess. The paper's method subtracts a straight-line background over 0.40–0.65 mV, which reduces this risk; no robustness check to the window is given (P-11).

**Standard practice.** A plot of shoulder amplitude vs position, with the noise of the extraction, and a denser line through a vacancy would make this quantitative (P-3, P-9).

**Strongest reading.** At both vacancies the shoulder is strongly suppressed relative to positions ≥ 0.75 nm away, while the gap stays open; the fivefold figure and the ≈ 1 nm extent are stated rather than shown, and the extent is at the sampling limit.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(f); End Matter p. 7
- **Would settle it:** the shoulder amplitude plotted against position along a densely sampled line through a vacancy, with its extraction uncertainty.

### C-04: Suppression extent much shorter than ξab ≈ 20 nm

**Check.** [C-003] gives ξab(0) = 20.3 nm; even taking C-03's extent at its sampling limit (≈ 1–1.5 nm), it is an order of magnitude shorter. The comparison stands.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-05: Reduced SbV pz tunneling rather than local suppression of superconductivity

**Claim (verbatim).** "The persistence of the fully open gap, together with the localized suppression of the shoulder, is consistent with a reduced SbV pz tunneling contribution rather than local suppression of superconductivity." (p. 2)

**Internal evidence.** The gap edge, the depth and the main peak are unchanged at the vacancies (C-01, C-02) while only the shoulder weakens over less than ξab (C-03, C-04). Local suppression of superconductivity would be expected to reduce the gap or the peaks over a length of order ξ, which is not seen.

**Literature.** [C-008] reports an isotropic gap on the Sb 5p sheet and an anisotropic one on a V 3d sheet, so orbital-dependent tunneling weights are plausible in this material.

**Alternatives.** A local change in band structure (e.g. a shifted van Hove feature) at the defect could also remove a shoulder without affecting superconductivity; the paper lists band-structure origins in its Discussion and does not claim to distinguish them. The wording "consistent with" is matched to the evidence.

**Standard practice.** Not applicable beyond C-03's gaps.

**Strongest reading.** The claim as written (a statement of consistency, with local suppression of superconductivity disfavoured by the unchanged gap).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(f), p. 2; C-003; C-008

### C-06: Cs adatoms do not appreciably alter the gap

**Claim (verbatim).** "The spectra are nearly unchanged, showing that residual Cs adatoms do not appreciably alter the superconducting gap." (p. 2)

**Internal evidence.** The comparison of Cs-rich and Cs-free regions (after gathering adatoms with the tip) is described but no spectrum, image or number is shown.

**Literature.** [C-001] reports that Cs adatoms on the Sb surface "do not affect the superconducting gap", so the claim is plausible and agrees with prior work.

**Alternatives.** Not assessable without data.

**Standard practice.** The two sets of spectra overlaid, with the images before and after manipulation (P-6, P-10).

**Strongest reading.** Asserted, consistent with the literature; not shown here.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2 (no figure); C-001
- **Would settle it:** the averaged spectra from Cs-rich and Cs-free regions overlaid, with the topographs.

### C-07: Neither Cs adatoms nor SbV vacancies introduce detectable in-gap states

**Claim (verbatim).** "this result shows that neither residual Cs adatoms nor isolated SbV vacancies introduce detectable in-gap states." (p. 2)

**Internal evidence.** The vacancy half is shown (C-01, Fig. 2(f)); the Cs half rests on C-06, whose data are not shown.

**Literature.** Agrees with [C-001].

**Alternatives.** As for C-01 and C-06.

**Standard practice.** As for C-06.

**Strongest reading.** Isolated SbV-site defects introduce no detectable in-gap states (shown); the same for Cs adatoms is asserted.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-06
- **Basis:** paper: Fig. 2(f), p. 2; C-001
- **Would settle it:** as for C-06.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (D-05)
- Registry changes made in this phase: none
