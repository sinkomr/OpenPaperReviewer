# Group D: Transient reflectivity

### D-01: Equilibrium peak and weak-pump response

**Check.** The peak moves from about 1.98 to 1.77 eV below 1 mJ/cm2 and loses height (Figs. 3A, S13C); "slight" understates a 0.2 eV shift.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3A, S13A
- **Summary:** Suppression and redshift are clearly seen.

### D-02: Splitting of CT resonance

**Claim (verbatim).** "as the pump fluence crosses a critical threshold of F∗ ≈ 1.25 mJ/cm2 , the CT resonance bifurcates into two distinct peaks" (Sec. IV; Fig. 3A)

**Internal evidence.** Above 1.26 mJ/cm2 the spectra are nearly straight lines with a small step near 2.05-2.1 eV, of order 0.002 in R, comparable to point scatter. The lower "peak" near 1.7 eV is at the edge of the window (data start near 1.68 eV), so no maximum is seen there. At 1.26 the single-peak fit in S13A sits at the low feature with nothing evident at 2.1. F* is one of the sampled fluences (neighbours 0.94 and 1.89), with no uncertainty.

**Literature.** No other report was opened.

**Alternatives.** Broadened peak on a changing background; depth-graded optical constants (pump depth 61.5 nm, probe deeper); chirp correction. None is tested.

**Standard practice.** Two-peak fit with chi2, parameters and uncertainties, wider window, optical constants via Kramers-Kronig or thin-film modelling (P-5, P-13).

**Strongest reading.** The line shape near 1.7-2.1 eV changes at high fluence and a shoulder appears between about 1 and 2 mJ/cm2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3A, S13A,B
- **Would settle it:** Probe down to about 1.3 eV on a denser fluence grid and compare one- and two-resonance dielectric-function fits.
- **Summary:** A weak shoulder near 2.1 eV appears at high fluence; two distinct peaks and a sharp threshold are not shown.

### D-03: Fit statistics and reflectivity deviation

**Claim (verbatim).** "once the fluence surpasses F∗ , the mobility of carriers sufficiently screens the laser field, causing the reflectance R(E0 ) to abruptly deviate from its low-fluence linear extrapolation" (SI Sec. 9, p.28; Fig. S13B,C)

**Internal evidence.** S13C: slope is about 0.034 per mJ/cm2 from 0 to 0.25 and 0.014 from 0.25 to 1.26, so the response is sublinear from the start and saturates smoothly; the line passes between scattered points. S13B: chi2 is 2.4 already at 0.63, outside the stated 1 +- 0.24, and two-peak chi2 is absent, so necessity of a second peak is not tested.

**Literature.** None cited.

**Alternatives.** Ordinary saturation of bleaching gives the same curve.

**Standard practice.** Model comparison (P-13).

**Strongest reading.** R(E0) departs from the low-fluence line above about 1.2 mJ/cm2, gradually, and a single skew Gaussian fits worse there. Abruptness and screening as the cause are not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S13B,C
- **Would settle it:** Report two-peak chi2 with a penalised model comparison, and fit S13C to a smooth saturation law.
- **Summary:** R(E0) does leave the linear extrapolation, but gradually; screening is not tested and only single-peak chi2 is shown.

### D-04: Heating and screening excluded

**Claim (verbatim).** "Neither heating [13] nor dielectric screening [42] can account for this behavior" (Sec. IV)

**Internal evidence.** Argument only.

**Literature.** C-009 (abstract) describes temperature dependence of a single peak.

**Alternatives.** Depth inhomogeneity and fit artefacts are not addressed.

**Standard practice.** Temperature-dependent comparison or estimate of lattice heating (P-4).

**Strongest reading.** Uniform heating is unlikely to create a second resonance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-009
- **Would settle it:** Static reflectance at elevated temperature compared with the pumped spectra.
- **Summary:** Plausible for a new resonance, but argued only and other causes are not addressed.

### D-05: Below structural threshold

**Check.** Gedik et al. report a threshold of about 0.12 photons per Cu (C-008), 3.6 times the 0.033 at F*. Their sample was doped La2CuO4+d and the pump differed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-008
- **Summary:** 0.033 per Cu against a reported 0.12.

### D-06: Splitting on chemical doping

**Claim (verbatim).** "a similar splitting occurs upon chemical doping in La2−x Srx CuO4 [12, 44]" (Sec. IV)

**Internal evidence.** None.

**Literature.** Uchida (C-010, abstract) reports weight moving from the CT excitation to excitations below 1.5 eV; Kim (C-011, abstract; Ca-doped films, not Sr) does not mention a split peak. Full texts were not read, so whether they show one is unknown.

**Alternatives.** Not applicable.

**Standard practice.** Point to the spectrum showing it.

**Strongest reading.** Doping redistributes CT spectral weight (C-010). The paper itself notes a different energy scale.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-010; C-011
- **Would settle it:** The figure in [12] or [44] showing two peaks near the CT energy.
- **Summary:** Only abstracts of the cited works were read; they neither show nor rule out a split CT peak.

### D-07: Reorganization of many-body manifolds

**Claim (verbatim).** "We demonstrate that photo-doping triggers a fundamental reorganization of the many-body manifolds above a critical excitation density" (Abstract; Sec. IV)

**Internal evidence.** Experiment: D-02. Model: a parabolic-like upper band above A0c (F-04) at a higher density (F-03).

**Literature.** Densities of transient metallicity are comparable (D-08).

**Alternatives.** Saturation, depth inhomogeneity, Drude screening, lattice effects (C-013 reports lattice-coupled 3D metallicity in this density range).

**Standard practice.** A tier-3 claim needs a probe of the electronic structure, for example momentum-resolved or broadband optical constants (P-6).

**Strongest reading.** Photodoping of order 0.03 per Cu changes the optical response at the CT edge.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3A, S13, 4
- **Would settle it:** Time-resolved ARPES or broadband ellipsometry across F* showing the predicted change.
- **Summary:** A high-fluence change in the CT line shape is seen; its identification as a many-body reorganization rests on a weak shoulder and a 1D model.

### D-08: Above metallicity densities

**Claim (verbatim).** "The critical fluence we observe lies well above the excitation densities at which transient metallicity has previously been reported in photo-doped La2 CuO4" (Sec. IV)

**Internal evidence.** F* = 1.25 mJ/cm2 is 0.033 per Cu.

**Literature.** Baldini et al. (C-013, full text) used 0.023-0.075 per Cu to exceed the in-plane metallicity threshold and state 0.023 is still above it: F* is at least 1.4 times the threshold, by an unknown factor. Okamoto (C-014) abstract gives no number for La2CuO4. Novelli et al. (C-015) worked near 0.004 photons per formula unit, well below F*.

**Alternatives.** Different absorption conversions add uncertainty.

**Standard practice.** Quote the densities compared (P-9).

**Strongest reading.** F* is above the metallicity threshold.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-013; C-014; C-015
- **Would settle it:** State the threshold density taken from [38] and convert both on one convention.
- **Summary:** F* is above the cited threshold but not shown to be well above it.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02, D-07
- Registry changes made in this phase: none
