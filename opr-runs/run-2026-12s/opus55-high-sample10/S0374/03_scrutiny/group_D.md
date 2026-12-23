# Phase 3, Group D: Raman signatures of the CDW

### D-01: New modes below TICDW, 14 in HO and 5 in VO

**Claim (verbatim).** "As the temperature decreases, multiple new modes (Figure 5a-b and Supporting Information Figure S3a-c) appear below TICDW, indicating the formation of CDW superlattice. … In HO, a total of fourteen new Raman modes appear, while in VO only five new Raman modes have been detected and identified." (p. 8)

**Internal evidence.** The 4 K and 30 K spectra in Fig. 5a show peaks absent at 300 K, labelled Z1*–Z14* (HO) and Z1′–Z5′ (VO). Fig. S3a shows them in fitted 3.5 K spectra. Table S1 lists 14 and 5.
- Fig. 5b tracks them. Most vanish near TICDW. Z14* (HO), Z3′ and Z4′ (VO) persist to 150–180 K, and the paper says so.
- In VO, the 4 K and 300 K spectra (Fig. 5a, lower) differ less visibly than in HO, consistent with fewer new modes.
- Several HO "new" modes (Z4*–Z7*, 124–135 cm⁻¹) lie within a few cm⁻¹ of one another and of N10 (134–135 cm⁻¹). Counting them depends on the multi-peak fit (Fig. S3a), whose constraints are not stated.

**Literature.** New Raman modes below a CDW transition are the standard signature of superlattice formation [refs 2, 29, 39; not opened]. Not disputed.

**Alternatives.** Some new peaks could be intrinsic modes that become resolved as lines narrow on cooling. The calculated modes not seen at 300 K (e.g. 62.04, 135.59, 151.03, 244.43 cm⁻¹; Table S1) are candidates. For the modes that vanish at TICDW, this is not likely.

**Standard practice.** Raw spectra are shown (P-10). HO and VO are visibly different data (P-19). The number of crystals is not stated (P-20).

**Strongest reading.** Many new modes appear below TICDW, more of them in HO than in VO. That fits the formation of a CDW superlattice. The exact count depends on the fits.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a,b; Fig. S3a; Table S1
- **Summary:** New modes appear below TICDW, more in HO than in VO (Figs. 5, S3; Table S1). The exact count rests on multi-peak fits.

### D-02: The new modes are zone-folded modes

**Claim (verbatim).** "These behaviours are analogous to the characteristics of the zone-folded (ZF) modes. Hence, these emerging modes are expected to be ZF modes" (p. 8)

**Internal evidence.** For the modes that appear at TICDW and vanish above it (most of Z1*–Z13*, Fig. 5b), a ZF assignment is the standard reading.
- The flagship example, Z4′ at about 250 cm⁻¹ in VO, does not behave like a ZF mode (D-03). Above TICDW its intensity rises to more than its 3.5 K value, and the mode persists to 150 K.
- No check is made that the folded frequencies match the calculated dispersion at q_CDW. Fig. 3a would allow one at qb ≈ 0.5.

**Literature.** ZF behaviour (intensity going as the order parameter squared and vanishing at Tc) is the standard criterion [refs 40–43, not opened].

**Alternatives.** Intrinsic weak modes or second-order features, for the modes that persist far above TICDW. Not excluded.

**Standard practice.** Compare the ZF frequencies with the bulk dispersion at q_CDW (P-8). Not done; optional.

**Strongest reading.** The modes that vanish at TICDW are plausibly zone-folded. Those that persist to 150–180 K, including Z4′, are not shown to be.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b,c; Fig. 3a
- **Would settle it:** a comparison of the new-mode frequencies with calculated phonon frequencies at q_CDW, and intensity against T, for each new mode, set against (order parameter)².
- **Summary:** A ZF assignment is reasonable for modes that vanish at TICDW, but not for those that persist to 150–180 K, such as Z4′.

### D-03: Behaviour of the ~250 cm⁻¹ mode

**Claim (verbatim).** "the temperature dependence of the most prominent 𝑍13∗/ 𝑍4′ (~250 cm-1) modes (Figure 5c) reveals a minimal redshift of (< 2 cm-1) in ω(T), accompanied by a gradual broadening in FWHM, a reduction in integrated intensity, and eventual disappearance above TICDW" (p. 8)

**Internal evidence.** Fig. 5c, 300 dpi crop:
- Frequency change < 2.5 cm⁻¹: agrees.
- VO intensity: about 1.55 at 3.5 K, falling to about 0.6 at about 68 K, then *rising* to about 1.05 (100 K), 1.4 (120 K) and 1.7 ± 0.1 (150 K). VO FWHM rises to about 20 cm⁻¹. The mode does not disappear above TICDW. The paper itself says Z4′ "remains detectable upto T ~ 150 K" (p. 8).
- HO: the intensity falls to about 0.45 at about 70 K, and there are no points above. Consistent with the claim.

**Literature.** None needed.

**Alternatives.** None. This is a statement about the figure.

**Standard practice.** Figure and text should agree (P-18).

**Strongest reading.** In HO the 250 cm⁻¹ mode loses intensity and is lost by about 70 K. In VO the same-frequency mode has a minimum at TICDW and then regains intensity up to 150 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5c (VO intensity and FWHM); p. 8
- **Would settle it:** the VO spectra near 250 cm⁻¹ from 60 to 200 K with their fits, showing what carries the intensity above TICDW.
- **Summary:** Fig. 5c shows the VO 250 cm⁻¹ intensity rising above TICDW to 1.7 at 150 K, not falling and disappearing.

### D-04: ZF modes prominent in HO, so zone folding is affected by anisotropy

**Claim (verbatim).** "Notably, the emerged ZF modes are prominent when the 𝐸⃗𝑖 is aligned along the crystallographic b-axis (HO), suggesting that the underlying zone-folding is strongly affected by structural anisotropy." (p. 8)

**Internal evidence.** The observation holds (D-01). The inference does not follow from it.
- Which Raman channel (bb or cc) a folded mode appears in is set by the components of its Raman tensor in the superstructure. It is not set by the direction of q_CDW.
- Since q_CDW lies along b, every folded mode comes from folding along b. Seeing more of them in the bb channel shows how their tensors are made up, which is a statement about polarization selection, not about how far zone folding happens in each direction.

**Literature.** None opened.

**Alternatives.** Raman-tensor selection, or resonance at 633 nm differing between the bb and cc channels. Neither is excluded.

**Standard practice.** Angle-resolved polar plots of the ZF modes (P-26). Done only for normal modes (Fig. S2).

**Strongest reading.** The CDW-induced modes have much larger bb than cc Raman tensor components.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a,b; SI p. 5
- **Would settle it:** polar plots and cross-polarized spectra of the ZF modes, giving their symmetry in the CDW phase.
- **Summary:** More ZF modes in bb is a fact about Raman selection. It does not show that zone folding itself is anisotropic.

### D-05: Persistence above TICDW as CDW fluctuations

**Claim (verbatim).** "The existence of these modes in both HO and VO, above TI-CDW, provides a signature of residual short-range CDW correlations or dynamic fluctuations persisting into the normal state, which is in agreement with the electron-diffraction reports of second-order superlattice reflections persisting up to T ~ 200 K.[19]" (p. 8)

**Internal evidence.** Z14* persists to about 180 K, and Z3′ and Z4′ to about 150 K (Fig. 5b). The Z4′ intensity rises above TICDW (D-03). That is not what fading fluctuations would look like, and it weakens this mode as evidence.

**Literature.** Watson et al. [C-001] state that "the fluctuations associated with the 2q order persist up to 200 K". They attribute this to a structural study (their ref. 16, Lüdecke et al.), not to [19]. Ref. [19] was not reached, so the paper's attribution is unverified. Persistence of 2q fluctuations to 200 K is, however, reported in the literature.

**Alternatives.** Some modes above TICDW may be intrinsic or second-order. Not excluded.

**Standard practice.** Show the intensity of each persisting mode against T, together with a criterion for "detectable" (P-8).

**Strongest reading.** Some new modes survive well above TICDW. That is consistent with the CDW (2q) fluctuations to about 200 K reported in the literature, but they are not shown to be CDW-derived.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b,c; C-001
- **Would settle it:** diffraction or diffuse scattering on the same crystals at 61–200 K, set against the ZF-mode intensities.
- **Summary:** Some modes persist above TICDW, consistent with reported 2q fluctuations, but the anomalous VO intensity of Z4′ argues against reading all of them as CDW-derived.

### D-06: Red shifts of N14, N16 and N19

**Check.** Read from Fig. 6a (3.5 → 300 K): N14 185.3 → 182.9 (2.4), N16 218.2 → 215.5 (2.7), N19 283.6 → 277.5 (6.1 cm⁻¹), each ± 0.1 cm⁻¹. These agree with "~2.3, ~2.5, ~5.8". The FWHM rises with T above TICDW (Fig. 6b).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The quoted shifts agree with Fig. 6a to within about 0.3 cm⁻¹.

### D-07: Deviation from the anharmonic fits below TICDW

**Check.** Below about 61 K, ω lies above the fitted curve by about 0.2 (N14), 0.5 (N16) and 0.8 (N19) cm⁻¹. That is two to eight times the error bars (about 0.1 cm⁻¹; Fig. 6a).
- The N14 FWHM rises on cooling, from 1.9 to 3.4 cm⁻¹, while N16 and N19 fall below their fits (Fig. 6b). So the deviation is real but differs in sign between modes.
- Recomputing the fits from Table S2 with the printed form [exp(ħω0/2kBT) − 1]⁻¹ reproduces the plotted curves: N14 gives 182.7 at 300 K, against about 182.9 read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 6 shows deviations of 0.2–0.8 cm⁻¹ from the anharmonic fits below TICDW, well above the error bars.

### D-08: The deviations indicate an e-ph interaction

**Claim (verbatim).** "indicating an involvement of additional e-ph interaction." (p. 9)

**Internal evidence.** The deviations start at TICDW (D-07), so they are tied to the CDW. A frequency change at a CDW transition comes from two contributions: the phonon self-energy from coupling to electrons, and the change in force constants from the static distortion and the new periodicity. The paper does not separate the two. Opposite signs of the FWHM anomaly in different modes (D-07) suggest more than one mechanism.

**Literature.** Ref. [39] uses the same argument for GdTe3 (not opened).

**Alternatives.** The structural (static-distortion) renormalization. Laser heating, which would shift the true T scale, is not addressed (P-24). Neither is excluded.

**Standard practice.** A test that discriminates, such as doping, or comparison with calculated frequencies in the distorted structure (P-8). Optional at this level of claim.

**Strongest reading.** These phonons are renormalized at the CDW transition, which shows coupling of the lattice to the CDW order. That is the e-ph interaction in a general sense, without identifying the channel.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a,b
- **Would settle it:** frequencies calculated for the distorted CDW structure, compared with the measured shifts.
- **Summary:** The anomalies show the lattice coupling to the CDW, but not an e-ph self-energy rather than the static distortion.

### D-09: Intensity maximum at TICDW

**Check.** Fig. 6c shows the integrated intensities of N14, N16 and N19 peaking at the dashed line (about 61 K): 1.65, 3.55 and 2.25 (a.u.). Below that they fall to 1.3, 1.85 and 0.9 at 3.5 K, and they fall 3–6× from TICDW to 300 K.
- The Stokes Bose factor would make raw intensities *rise* with T (n + 1 ≈ 1.7 at 300 K for 181 cm⁻¹). So the high-T decrease is not thermal population.
- How intensities were normalized across temperature is not stated (P-9). The observation as plotted holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 6c shows the stated intensity maximum at about TICDW. How the intensities were normalized across T is unstated.

### D-10: Intensity changes reflect coupling to the order parameter and partial gapping

**Claim (verbatim).** "which indicates a coupling of these Raman modes with CDW order parameter … In the CDW phase, the opening of a partial CDW gap reduces the available electronic density of states, causing the reduction in integrated intensity below TI-CDW." (p. 9)

**Internal evidence.** No electronic quantity is measured. The electronic Raman background, which would be expected to change when a gap opens, is not shown.
- Raman intensity at 633 nm depends on resonance with interband transitions, which a CDW gap would change. The paper's explanation, the density of states at EF, is offered without any test.
- The intensities lack a stated normalization (D-09). Optical focus can drift in a cryostat, and that is not addressed.

**Literature.** Analogies to ErTe3 and VSe2 [46, 2] (not opened).

**Alternatives.** Resonance changes. Changes in the optical constants of the sample, such as absorption depth. Focus or alignment drift. None is excluded.

**Standard practice.** Normalize to a reference (a T-independent line, or the substrate or laser line), correct for the Bose factor, and give excitation-energy dependence (P-9).

**Strongest reading.** The intensities of these modes change at TICDW, which shows that the Raman cross-section is sensitive to the CDW.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c; p. 9
- **Would settle it:** intensities normalized to a reference, measured at two excitation wavelengths, together with the electronic Raman continuum across TICDW.
- **Summary:** The mechanism (loss of DOS at EF) is asserted. Normalization, resonance and focus drift are not addressed.

### D-11: The anomalies together indicate CDW superlattice formation

**Check.** New modes (D-01), phonon anomalies starting at TICDW (D-07) and intensity changes (D-09) together show the lattice reconstruction at the known CDW transition. Superlattice formation is the established nature of this transition [C-001], and the Raman data fit it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 5, 6; C-001
- **Summary:** Three Raman signatures at TICDW fit superlattice formation at the known CDW transition.

## Group D summary

- Verdicts: 5 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04, D-08, D-10, D-11
- Registry changes made in this phase: none
