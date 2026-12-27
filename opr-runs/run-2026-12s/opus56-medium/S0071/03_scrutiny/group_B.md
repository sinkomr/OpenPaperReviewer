# Group B: Re edge: spectra, model and hole relaxation

Plot values were read from panels cropped at 330 dpi. "Digitized" and "refit" refer to work done for this review.

### B-01: two edges measured together

**Claim (verbatim).** "We simultaneously measure photodynamics at the Re O2 and Se M4,5 edges" (Abstract)

**Internal evidence.** Clear pump-induced signals appear at 42–49 eV and 55–61 eV. Fig. 1b lists only Re 5p and Se 3d core states. Fig. 2b has a plateau at 42.3–43.3 eV at both delays that the 5p-only model does not reproduce.

**Literature.** Photoemission on this compound, in the paper's ref. 9, puts Re 4f7/2 at about 40.7 eV and 4f5/2 at about 43.1 eV [C-003]. With band edges at −0.75 and +0.46 eV (Fig. 1c), 4f transitions to band-edge states fall at about 40 to 44 eV, and to higher conduction states up to about 46 eV. In WS2, 4f and 5p edges are both seen and are assigned separately, and both respond to carriers near the band edges [C-007].

**Alternatives.** Part of the 42–46 eV signal may be 4f to 5d absorption. Nothing in the paper excludes it. The 4f contribution may be weak; the paper gives no estimate.

**Standard practice.** All core levels in the probe window should be identified (P-20).

**Strongest reading.** Rhenium- and selenium-related transients were recorded together. Element specificity stands, since 4f is also rhenium; the 5p-only energy assignment at Re is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; Fig. 2b; C-003; C-007
- **Would settle it:** A static and transient calculation that includes the Re 4f levels.
- **Summary:** Signals near both edges are shown, but the "Re O2" window also contains Re 4f transitions that the paper never mentions.

### B-02: spectral change at 45 eV

**Claim (verbatim).** "The positive signal at ~45 eV shifts to higher energies (blueshift) with concomitant decreases in amplitude" (p. 5; Fig. 2a, 2b)

**Internal evidence.** At 0.07 ps there are two maxima, 44.9 and 46.15 eV. At 1.7 ps the upper one remains, at 46.3 eV, and the lower is a shoulder at about 45.1 eV. The map shows the 45 eV feature fading after 0.5 ps, not moving.

**Literature.** Not needed.

**Alternatives.** Two features with different decays look like a shift of the centre of the band.

**Standard practice.** A fitted peak position would separate the two.

**Strongest reading.** Low-energy absorption decays faster than high-energy absorption.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 2b
- **Would settle it:** Peak position against delay from a two-peak fit.
- **Summary:** The 45 eV peak loses amplitude relative to the 46.2 eV peak; a shift of the peak itself is at most about 0.2 eV.

### B-03: 0.8 ps time constant

**Check.** The points fall from 9 to about 3 (units of 1e-4) with scatter near 1, and the drawn curve with τ = 0.8 ± 0.2 ps follows them. The fit function and the meaning of the uncertainty are not given. Whether the decay is hole thermalization is judged in B-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Summary:** A decay near 0.8 ps to about a third of the peak is visible; what decays is an amplitude.

### B-04: 0.4 eV shift

**Claim (verbatim).** "The spectral shift associated with hole thermalization in the VBs occurs on a timescale of 0.8 ± 0.2 ps, with an energy shift of ~0.4 eV" (p. 7)

**Internal evidence.** The cited panel is ΔOD averaged over 44–45 eV. It contains no energy axis. The value has no uncertainty or method. The model cutoff changes by 1.6 eV (3.1 to 1.5 eV) over the same interval, and the paper does not relate the two numbers.

**Literature.** Not needed.

**Alternatives.** A centroid shift could give 0.4 eV from unequal decay of two fixed peaks.

**Standard practice.** A shift needs a stated estimator.

**Strongest reading.** An amplitude decays in about 0.8 ps.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7; Fig. 2d
- **Would settle it:** A plot of peak or centroid energy against delay.
- **Summary:** Fig. 2d plots an amplitude in a fixed window; no figure shows a 0.4 eV shift.

### B-05: fit of theory to data at Re

**Claim (verbatim).** "This theoretical assignment agrees well with experimental spectra immediately following photoexcitation" (p. 6; Fig. 2b)

**Internal evidence.** At 0.07 ps the calculated maxima are at 44.0 and 45.95 eV; the measured ones are at 44.9 and 46.15 eV. Where the measurement peaks, near 44.9 eV, theory has a local minimum. At Se the calculated maximum is 0.5 eV low, with an extra shoulder at 55.3 eV. At late times the match is better at both edges. Curves are in normalized arbitrary units with an unstated scaling.

**Literature.** The method paper [ref. 33] was not needed for this check.

**Alternatives.** A different pair of cutoffs, a 4f contribution (B-01) or a gap error (A-02) could account for the offset.

**Standard practice.** Cutoffs were tried at 1.5, 2.0, 2.5 and 3.1 eV only (Figs S4, S5). A 0.9 eV peak error is more than half of the 1.6 eV change in Eh that the paper infers.

**Strongest reading.** The model gives the right number of peaks and the right trend with delay.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b; Fig. S4c; SI p. 19
- **Would settle it:** A fit over a fine grid of Eh and Ee with residuals and confidence regions.
- **Summary:** Two peaks appear in both, but the lower one is calculated 0.9 eV too low, and only four cutoffs were compared by eye.

### B-06: holes thermalize

**Claim (verbatim).** "there is significant thermalization of holes at the Re O2 edge following photoexcitation, but minimal thermalization of electrons" (pp. 6–7)

**Internal evidence.** The relative loss of the 45 eV feature is a real change of spectral shape. Absorption near the band edge (45.9–46.3 eV, Fig. 4a) falls only from about 8.6 to 7.8 (1e-4, linear trend) over 1.9 ps while the 44–45 eV signal falls from 9 to about 3 (Fig. 2d). Uniform loss of holes would lower both, so loss alone does not explain the data. The BSE trend with falling Eh has the same sense. But the model fills every state from the band edge to the cutoff, so lowering Eh from 3.1 to 1.5 eV removes most of the holes: the calculated 46 eV peak falls from 10.7 to 3.6 (1e-4, Fig. S4c). The SI says the model "does not account for carrier density". Cooling at fixed number was therefore not modelled. The electron half of the sentence is judged in D-02.

**Literature.** The paper's ref. 6 reports fast Auger recombination in this material, with a rate cubic in density and effective lifetimes near 20 ps at the densities used there [C-004]. That lifetime shortens as density rises. In WS2 the integrated signal was used to separate recombination from relaxation [C-007].

**Alternatives.** (1) Auger loss or (2) diffusion out of the few-nanometre probed depth, each possible as a contribution beside cooling but not as the only cause. (3) Lattice heating or 4f absorption, not discussed. (4) Hole cooling, consistent.

**Standard practice.** A fluence series and an integrated-signal analysis are normal for this question (P-21).

**Strongest reading.** Absorption assigned to deep holes decays in about 0.8 ps, faster than absorption near the band edge. Cooling is the most likely cause; how far the holes cool, and how much loss accompanies it, are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 2d; Fig. 4a; Fig. S4c; SI p. 19; C-004
- **Would settle it:** Fluence dependence of the 0.8 ps decay, with integrated hole and electron signals tracked.
- **Summary:** Fast loss of low-energy absorption beside a nearly constant band-edge signal fits hole cooling, but the model does not conserve holes, so the extent of cooling is not established.

### B-07: SVD component 1 as hole thermalization

**Claim (verbatim).** "The first component is best described by hole thermalization in the VBs, as demonstrated by our BSE theory" (p. 7; SI p. 17)

**Internal evidence.** A single SVD component is one spectrum multiplied by one time trace. Fig. S2a shows this: the ratio of the 46.25 and 45.2 eV maxima is 11.0/9.45 = 1.16 at 0.07 ps and 6.8/5.85 = 1.16 at 1.5 ps. Thermalization is, by the paper's account, a change of shape, so it can only appear through other components. Component 1 also has the negative feature at 48.0 eV, which the paper assigns to electrons, and that feature decays in step with the "hole" peaks.

**Literature.** Not needed; this is a property of the decomposition.

**Alternatives.** Component 1 is the average transient spectrum, holes and electrons together, decaying in amplitude. The shape change sits in components 2 and 3, whose average (Fig. S2b) is positive at 44.7 eV and negative at 46.5 eV.

**Standard practice.** SVD vectors are orthogonal by construction and are not in general physical species. They need rotation or a kinetic model.

**Strongest reading.** Three components suffice to reconstruct the map; the first is the mean transient.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S2a; SI p. 17
- **Would settle it:** A global fit with physical basis spectra, compared with the raw singular vectors.
- **Summary:** Component 1 keeps one spectral shape at all delays and contains the electron bleach, so it cannot represent hole thermalization.

### B-08: band gap renormalization seen

**Claim (verbatim).** "SVD reveals that BGR is observed around ~46.5 eV" (p. 7)

**Internal evidence.** Page 6 assigns the increased absorption at 44–46.5 eV mainly to holes, and the hole-only model has a peak at 46 eV at every Eh (Fig. 2c). Page 7 assigns 46.5 eV to renormalization. Page 7 expects a red shift at time zero; the later blueshift on page 5 could be its recovery, but no trace of the shift against delay is shown. Component 3 is never plotted alone, only averaged with component 2. No spectrum with a reduced gap was calculated.

**Literature.** Gap renormalization is expected at this density on general grounds.

**Alternatives.** Holes near the band edge explain a 46 eV peak without renormalization.

**Standard practice.** An assignment needs a basis spectrum.

**Strongest reading.** A third component is needed in the reconstruction; its origin is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5; p. 7; Fig. S2b; Fig. 2c
- **Would settle it:** A calculated spectrum with a reduced gap, compared with component 3 alone.
- **Summary:** The 46.5 eV feature is also assigned to holes, component 3 is never shown alone, and no spectrum with a reduced gap was calculated.

### B-09: decomposition into four channels

**Claim (verbatim).** "enabling decomposition of excited-state dynamics into the contributions of electron, hole, band gap, and phonon dynamics occurring around Re and Se atoms" (Abstract; p. 11)

**Internal evidence.** State filling gives positive (hole) and negative (electron) features at both edges, which is a useful separation. The further split rests on B-07 and B-08, which fail. The SVD, the gap signal and the phonon signal are reported only at the Re edge, although page 11 says all four are "observed and separated at both Re and Se sites". The three-component reconstruction (Fig. S2c) is displaced by about +0.7 eV from the data it is said to agree with: maxima at 45.6 and 46.9 eV against 44.9 and 46.2 eV in Fig. 2a.

**Literature.** Core-level transient absorption can separate electrons and holes when they are spectrally isolated [C-007].

**Alternatives.** The energy offset may be a plotting error.

**Standard practice.** Basis spectra from theory or reference measurements (P-11).

**Strongest reading.** Electron-like and hole-like features are distinguished by sign and energy at both edges.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S2; pp. 7, 10, 17
- **Would settle it:** The same global fit at both edges with calculated basis spectra for each channel.
- **Summary:** Positive and negative features are resolved at both edges, but the SVD does not separate physical channels and gap and phonon signals are given only at Re.

## Group B summary

- Verdicts: 1 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-05, B-06, B-07, B-08
- Registry changes made in this phase: none
