# Group D: trARPES gap and dynamics

### D-01: Both regions appear in all four maps

**Check.** The maps show transient gain near E_F and near 0.5–0.6 eV at time zero.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both regions appear in all four maps.

### D-02: The CBM-window traces keep rising until roughly 0.5 ps or later

**Claim (verbatim).** "Upon pumping, the excited electron population rapidly thermalises within ≈ 150 fs via electron-electron intraband scattering, reaching the minimum of the conduction band (CBM)" (§III, p. 4)

In Fig. 3c,d,g,h the upper-window (E2, blue) traces and fits peak at about 0.5 to 0.8 ps (±0.2 ps read), well after the 100 fs resolution. A 150 fs filling time of the CBM is not what is plotted. The e-e mechanism is not tested.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d,g,h
- **Would settle it:** Fit and quote the rise time of the CBM trace with the resolution deconvolved.
- **Summary:** The CBM-window traces keep rising until roughly 0.5 ps or later.

### D-03: 2.35±0.06 and 2.4±0.2 ps agree

**Check.** The printed constants agree. The phonon-assisted mechanism is the usual reading and is not tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 2.35±0.06 and 2.4±0.2 ps agree.

### D-04: These are separations from a population at E_F, bounds on a gap rather than the gap, with no uncertainty

**Claim (verbatim).** "The size of the band gap, defined here as the energy separation between E1 and E2, is 0.554 eV for the FM and 0.487 eV for the AFM samples, respectively." (§III, p. 4)

E1 sits at E_F, where the valence band crosses; the valence-band maximum lies at or above E_F and is not measured, so E2 − E1 bounds the gap from above under a rigid-band reading. No extraction method or uncertainty is given, the total resolution is 100 meV, and three decimals are not justified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §III p. 4; Fig. 3
- **Would settle it:** Fit both features, state uncertainties, and locate the VBM.
- **Summary:** These are separations from a population at E_F, bounds on a gap rather than the gap, with no uncertainty.

### D-05: Only the abstract of the cited work was reachable and it gives no gap values

**Claim (verbatim).** "These values are consistent with the work of Xi et al. [35] where a 7.2 eV probe was used, although here the gap in FM MST is slightly smaller." (§III, p. 4)

The abstract [C-009] reports trARPES on AFM and ferrimagnetic MST but no gap numbers.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-009
- **Would settle it:** Quote the values of [35] next to the present ones.
- **Summary:** Only the abstract of the cited work was reachable and it gives no gap values.

### D-06: The printed values differ by 67 meV, not 100 meV

**Claim (verbatim).** "The 100 meV difference in the gap size of the FM and the AFM samples reflects the difference in Mn content" (§III, p. 4)

0.554 − 0.487 = 0.067 eV; from the figure labels, 0.55 − 0.49 = 0.06 eV. Attribution to Mn content from one crystal each, with 100 meV resolution and no uncertainty, is also untested.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §III p. 4
- **Would settle it:** Correct the number and give uncertainties.
- **Summary:** The printed values differ by 67 meV, not 100 meV.

### D-07: The slow constant is nearly unchanged; the faster E1 constant rises from 0.57 to 0.97 ps

**Claim (verbatim).** "the recombination dynamics remain unchanged in the FM sample" (§III, p. 4)

Upper window: 2.35±0.06 to 2.6±0.1 ps (difference 0.25±0.12). Lower window: 0.57±0.02 to 0.97±0.05 ps, a 70% change. The VB constant goes from 1.4±0.9 to 2.8±0.3 ps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d
- **Would settle it:** State which channel is meant and report the others.
- **Summary:** The slow constant is nearly unchanged; the faster E1 constant rises from 0.57 to 0.97 ps.

### D-08: The printed constants give 0.7±0.2 ps

**Claim (verbatim).** "they become slower by 1 ps in the AFM sample" (§III, p. 4)

3.10 − 2.4 = 0.70 ps, with sqrt(0.05² + 0.2²) = 0.21 ps. The lower window is unchanged (0.83 to 0.86 ps).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3g,h
- **Would settle it:** Correct the number.
- **Summary:** The printed constants give 0.7±0.2 ps.

### D-09: The labels give 20 and 30 meV, within an unquantified error at 100 meV resolution

**Claim (verbatim).** "a reduce by ≈ 30 meV is observed upon hydrogenation in both cases" (§III, p. 4)

Labels: 0.55 to 0.53 eV (FM) and 0.49 to 0.46 eV (AFM). No uncertainty or method is given. The paper calls the effect subtle, but still reports it as observed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 labels; §II p. 2
- **Would settle it:** Gap fits with uncertainty on repeated cleaves.
- **Summary:** The labels give 20 and 30 meV, within an unquantified error at 100 meV resolution.

### D-10: The gap changes little within resolution; some time constants change by 30 to 70%

**Claim (verbatim).** "the band gap and picosecond carrier dynamics show only minor changes upon hydrogenation" (Abstract)

Gap: no change larger than a few tens of meV (D-09). Dynamics: FM lower-window constant +70%, AFM upper-window +30% (D-07, D-08). Whether those are "minor" is not defined, and the body presents the AFM slowing as a real H effect. Fluence per data set is not stated (P-12), so matching is unconfirmed.

Best reply: "picosecond" dynamics means the slow recombination from the CBM (§III p. 4), so the FM lower-window change (sub-picosecond) falls outside it, and the body reports the AFM slowing. The AFM +30% remains, so the claim needs narrowing.

Strongest reading: gap labels change by at most 30 meV and the slow decay stays in the range 2.4 to 3.1 ps.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** Matched-fluence data on repeated crystals with fitted uncertainties.
- **Summary:** The gap changes little within resolution; some time constants change by 30 to 70%.

### D-11: Defect healing is assumed, not measured, and the FM and AFM doses differ

**Claim (verbatim).** "Considering that hydrogen heals intrinsic defects in MST, it is expected to decrease their total concentration and therefore intensify the presence of hot electrons at the conduction band minimum." (§III, p. 4)

The argument also assumes saturation of HCl dosing, which the paper states as an assumption. Elastic defect scattering does not by itself set energy-relaxation time. Surface condition, carrier density and fluence are other causes of a changed lifetime.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: §III p. 4
- **Would settle it:** Defect counts and a dose series.
- **Summary:** Defect healing is assumed, not measured, and the FM and AFM doses differ.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-10
- Registry changes made in this phase: none
