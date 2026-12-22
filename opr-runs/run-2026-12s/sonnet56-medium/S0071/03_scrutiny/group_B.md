# Scrutiny, group B: Re O2 edge

### B-01: 45 eV blueshift

**Claim (verbatim).** "The positive signal at ~45 eV shifts to higher energies (blueshift) with concomitant decreases in amplitude." (p.5, Fig. 2a,b)

**Internal evidence.** Fig. 2b: maxima near 45.0 and 46.1 eV at 0.07 ps; at 1.7 ps one maximum near 46.3 eV with a shoulder near 45.2 eV. Fig. 2a: the 45 eV column fades while the 46.3 eV column stays. Fig. S2a, the dominant SVD component, keeps its peaks at 45.2 and 46.3 eV at every delay.

**Literature.** Screening changes can also shift core-level features [C-010].

**Alternatives.** Unequal decay of two fixed peaks reproduces an apparent blueshift of the weighted centre; nothing in the paper excludes it. A lattice-heating contribution is also not considered.

**Standard practice.** Fit peak positions against delay with uncertainties (P-3, P-10). Checklist: P-7, P-10, P-17, P-18.

**Strongest reading.** The spectral weight moves from the 45 eV region toward the 46.3 eV region on a sub-ps time scale.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2b, Fig. S2a
- **Would settle it:** A global fit with peak positions and amplitudes free, plotted against delay.
- **Summary:** The 45 eV feature loses intensity relative to 46.3 eV; a shift of the feature itself is not shown.

### B-02: CB bleach constant

**Claim (verbatim).** "There is a decrease in absorption (Fig. 2a, blue) that is centered around ~47.8 eV and does not shift spectrally or experience a decrease in amplitude." (p.5)

**Internal evidence.** Fig. S2a at 48.0 eV: about -2.4e-4 at 0.07 ps and -1.5e-4 at 1.5 ps (±0.2e-4). Components 2+3 are of order 0.1e-4 there and cannot cancel this. Fig. 2a, by eye, instead shows a negative region that does not fade. The two presentations disagree, and no trace at 47.8 eV is given.

**Literature.** None needed.

**Alternatives.** Carrier loss or cooling would reduce the bleach; the trace needed to decide is absent.

**Standard practice.** Plot the kinetic trace with its noise (P-20). Checklist: P-10, P-15, P-18.

**Strongest reading.** A negative signal persists near 47.8 eV out to 1.8 ps.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S2a, Fig. 2a
- **Would settle it:** A 47.8 eV kinetic trace with error bars.
- **Summary:** The dominant SVD component shows the negative feature shrinking by about 40% by 1.5 ps.

### B-03: 0.07 ps theory agreement

**Claim (verbatim).** "This theoretical assignment agrees well with experimental spectra immediately following photoexcitation, suggesting that transitions are being probed from deep VBs into CBs near the CBM." (p.6, Fig. 2b)

**Internal evidence.** Fig. 2b: the experimental curve peaks near 45.0 eV; the dashed theory curve peaks near 44.0 and 45.9 eV and dips to a minimum near 44.8 eV. The sign of the negative region near 47-48 eV is roughly reproduced.

**Literature.** None needed.

**Alternatives.** A smaller E_h, a different broadening or an energy-scale error might fit better; no goodness-of-fit is reported.

**Standard practice.** Quantitative residuals for the candidate cutoffs (P-4). Checklist: P-17, P-24.

**Strongest reading.** Theory reproduces the overall sign pattern (positive 44-46.5 eV, negative above 47 eV) but not the line shape.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** Residuals over a continuous range of E_h and E_e.
- **Summary:** At 0.07 ps the theory has a minimum where the experiment has its maximum near 45 eV.

### B-04: 1.7 ps lineout model

**Claim (verbatim).** "The orange dashed line in Figure 2b well describes the transient spectra at later times (1.7 ps). This lineout was modeled with a state-blocking Ee and Eh of 2.0 eV." (p.6)

**Internal evidence.** Fig. 2b orange dashed follows the 1.7 ps data from 41 to 46 eV and lies above it at 46.5-48 eV. Caption: holes filled 1.5 eV below the CBM at 1.7 ps. Text: E_h = 2.0 eV. SI Note 4.B fixes only E_e = 2.0 eV.

**Literature.** None.

**Alternatives.** One of the two numbers is a typo.

**Standard practice.** One value per quantity (P-15). Checklist: P-15.

**Strongest reading.** A state-filling model with reduced E_h approximates the late spectrum.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.6; Fig. 2 caption
- **Would settle it:** State which E_h was plotted.
- **Summary:** The curve follows the data roughly, but the caption gives E_h = 1.5 eV for the same curve while the text gives 2.0 eV.

### B-05: Theory describes blueshift

**Claim (verbatim).** "the blueshift observed experimentally at ~45 eV in Figure 2a is well described by BSE theory modeling hole thermalization at the Re O2 edge, with no electron thermalization modeled." (p.6)

**Internal evidence.** Fig. 2c and S4a: as E_h goes from 3.1 to 1.5 eV the peak at 46.0 eV stays in place and the peak near 44.0-44.2 eV disappears. There is no theoretical feature at 45 eV that moves.

**Literature.** None.

**Alternatives.** As for B-01.

**Standard practice.** Compare theoretical and measured peak positions numerically. Checklist: P-7, P-17.

**Strongest reading.** Theory predicts loss of low-energy intensity as holes cool, which is qualitatively like the observed redistribution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. S4a
- **Would settle it:** Extract the centroid against E_h and compare with the measured centroid.
- **Summary:** The hole-only theory removes intensity near 44 eV as E_h falls; it does not move a 45 eV peak.

### B-06: 0.8 ps, 0.4 eV shift

**Claim (verbatim).** "The spectral shift associated with hole thermalization in the VBs occurs on a timescale of 0.8 ± 0.2 ps, with an energy shift of ~0.4 eV (Fig. 2d)." (p.6-7, Fig. 2d)

**Internal evidence.** Fig. 2d plots ΔOD at about 44-45 eV against time with a fit of 0.8 ± 0.2 ps. A decaying intensity gives a time constant, not an energy shift. No figure or table yields 0.4 eV. The fit function is not stated, and the trace oscillates about the fit.

**Literature.** None.

**Alternatives.** Amplitude decay from recombination or trapping would give the same trace.

**Standard practice.** Show the position against delay and state its uncertainty (P-3). Checklist: P-3, P-16, P-17.

**Strongest reading.** The intensity at 44-45 eV decays with a time constant of about 0.8 ps.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Would settle it:** Peak-position or centroid trace with fit and uncertainty.
- **Summary:** Fig. 2d is an intensity trace; no peak position against time or derivation of 0.4 eV is shown.

### B-07: Hole but not electron cooling at Re

**Claim (verbatim).** "there is significant thermalization of holes at the Re O2 edge following photoexcitation, but minimal thermalization of electrons." (p.6-7; conclusion p.11)

**Internal evidence.** The 44-45 eV intensity decays with about 0.8 ps (Fig. 2d). The support for hole-only cooling is the four-cutoff BSE comparison, which misses the early line shape (B-03) and does not move the 45 eV peak (B-05). The negative feature also changes in Fig. S2a (B-02).

**Literature.** State filling in XUV transient absorption is an established probe [C-012]; band-gap and screening effects can shift core features and compete with it [C-010].

**Alternatives.** Pump heating of the lattice (estimated in the methods review at hundreds of kelvin), screening changes, carrier recombination (Auger recombination is reported for this material, with an effective lifetime of about 20 ps in the abstract [C-011], much longer than 0.8 ps; it is density-dependent and could be faster at this fluence) and unequal decay of two features. None is tested.

**Standard practice.** Global kinetic analysis with alternatives, and fluence dependence (P-6, P-7). Checklist: P-7, P-11, P-13, P-25.

**Strongest reading.** The Re-edge spectrum changes on a sub-ps scale in a way consistent with hole cooling; electron cooling is not resolved.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-d, Fig. 2c, Fig. S2a
- **Would settle it:** Fluence and pump-photon-energy dependence, with a global fit including a thermal component.
- **Summary:** Sub-ps spectral redistribution is seen; its attribution to hole cooling alone, with static electrons, rests on a model that fits poorly.

### B-08: SVD component assignment

**Claim (verbatim).** "The first component is best described by hole thermalization in the VBs, as demonstrated by our BSE theory in Figure 2c (top). The second and third components are well described by band gap renormalization (BGR) and absorption by electrons in the CBs." (p.7; SI Note 3)

**Internal evidence.** Each SVD component is one spectrum times one time trace. Fig. S2a shows component 1 at four delays as the same curve rescaled: peaks stay at 45.2 and 46.3 eV. It contains both the positive feature and the negative 47-48 eV feature assigned to electrons. Components 2+3 are more than ten times smaller (peaks near 8e-5 against 1.1e-3).

**Literature.** The components are orthogonal by construction; no kinetic or spectral model is applied to rotate them into species (P-26, [C-013], not opened).

**Alternatives.** Component 1 is the mean transient spectrum and 2-3 are small corrections to it.

**Standard practice.** Target analysis with a stated model, residuals and singular values (P-8). Checklist: P-10, P-18, P-26.

**Strongest reading.** Three components reproduce much of the data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S2a
- **Would settle it:** Show singular values, time traces and residuals, or fit a physical model.
- **Summary:** A single SVD component has one fixed spectrum, so it cannot describe a spectral shift from thermalization; it also contains the negative CB feature.

### B-09: Reconstruction agrees

**Claim (verbatim).** "The SVD reconstruction (c) agrees with transient XUV spectra of the Re O2 edge shown in Figure 2a in the main text." (Fig. S2 caption)

**Internal evidence.** At 1.2-1.8 ps the bright band in S2c sits near 46.8 eV with its edge near 47.3 eV; in Fig. 2a it sits near 46.3 eV with its edge near 46.8 eV. Colour scales and smoothing also differ. Components in S2a fall to zero near 47 eV, so S2a plus S2b would not give the S2c band.

**Literature.** None.

**Alternatives.** A plotting offset in one panel.

**Standard practice.** Show the residual map (P-9). Checklist: P-17.

**Strongest reading.** The reconstruction reproduces the two positive features and the negative band qualitatively.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2c, Fig. 2a
- **Would settle it:** Residual map on a common axis.
- **Summary:** Overall pattern matches, but late-time intensity in S2c lies about 0.5 eV above that in Fig. 2a.

### B-10: Band gap renormalization

**Claim (verbatim).** "SVD reveals that BGR is observed around ~46.5 eV." (p.7)

**Internal evidence.** Components 2+3 have a dip at 46.5 eV and a peak at 44.7 eV, about 6e-5. The BSE model does not include gap renormalization. The text (p.5) reports an increase of absorption at 46.5 eV that blueshifts, while p.7 describes a red shift.

**Literature.** Rossi et al. (ZnO, abstract) attribute blue shifts of core-exciton resonances to screening [C-010]; the abstract does not show a gap reduction of this kind.

**Alternatives.** Core-exciton screening, lattice heating, or SVD orthogonality artefacts.

**Standard practice.** A model predicting the BGR line shape (P-7). Checklist: P-7, P-26.

**Strongest reading.** A weak second spectral shape exists with structure near 46.5 eV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S2b; C-010
- **Would settle it:** BSE with a rigid gap reduction and changed screening compared with the residual.
- **Summary:** A small SVD remainder is named band-gap renormalization without any model or test.

## Group B summary

- Verdicts: 0 Supported, 5 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-07, B-08, B-10
- Registry changes made in this phase: none
