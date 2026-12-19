# Group E: Mott-transition interpretation

### E-01: Estimated Mott density of 9 × 10¹⁸ cm⁻³

**Claim (verbatim).** "the estimated Mott density (i.e., I0 > IP ), which is roughly 9×1018 cm−3 for (BA)2 PbI4" (p. 12)

**Internal evidence.** The value is cited to [45] (Mott's book) and [46] (Ghosh et al.); the paper gives no derivation, no Bohr radius or dielectric constant, and no dimensionality convention (a 3D density for a quantum-well exciton).

**Literature.** The abstract of [46] (C-003; full text not reachable) concerns photocurrent spectroscopy, carrier mobility, photogeneration yield and a binding energy; it does not mention a Mott density. My own order-of-magnitude check with the Mott criterion a_B n^(1/3) ≈ 0.25 gives n_M = 1.6 × 10¹⁹, 4.6 × 10¹⁸ and 2.0 × 10¹⁸ cm⁻³ for a_B = 1.0, 1.5 and 2.0 nm; those Bohr radii are my assumption, not taken from a source. A value near 10¹⁸ to 10¹⁹ cm⁻³ is therefore plausible; the specific value 9 × 10¹⁸ cm⁻³ is not shown.

**Strongest reading.** An order-of-magnitude Mott density of 10¹⁸–10¹⁹ cm⁻³ is reasonable for this material; the quoted number is not derived or confirmed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 12; C-003
- **Would settle it:** the derivation of n_M from stated exciton parameters, with its uncertainty, or the passage of [46] that gives it.
- **Summary:** plausible order of magnitude by my estimate; value underived and its source's abstract does not mention it.

### E-02: I₀ > I_P means carrier density above the Mott density

**Claim (verbatim).** "For pump intensities where the excited carrier density is above the estimated Mott density (i.e., I0 > IP )" (p. 12)

**Internal evidence.** The paper estimates the carrier density at no intensity. Calculation from quantities the paper gives (film thickness 0.18 µm, photon energy 1.204 eV, 370 fs, peak intensity as the pulse fluence I0·τ, and the paper's n_M = 9 × 10¹⁸ cm⁻³):

| I0 (GW/cm²) | incident photons (cm⁻²) | absorbed fraction that gives n_M | equivalent β_eff (cm/GW) |
|---|---|---|---|
| 18 | 3.5 × 10¹⁶ | 0.94% | 29 |
| 54 | 1.0 × 10¹⁷ | 0.31% | 3.2 |
| 90 | 1.7 × 10¹⁷ | 0.19% | 1.2 |
| 125 | 2.4 × 10¹⁷ | 0.14% | 0.6 |

(each absorbed pair uses two photons; the beam is treated as uniform over the film.) Two consequences. First, putting I_P at the Mott density needs an effective two-photon absorption of about 1 cm/GW at 90 GW/cm², which is more than six orders of magnitude below the |β| of 6.29 × 10⁶ cm/GW at the same intensity (and about four orders below 7 × 10⁵ cm/GW at 18 GW/cm², where 29 cm/GW is needed). Second, in the high-intensity regime the paper's own open-aperture data (Fig. 2c) show |1 − T_OA| up to about 0.55 at 125 GW/cm²; if even a tenth of the removed photons make pairs, the density is of order 10²⁰ to 10²¹ cm⁻³, 10² to 10³ times n_M. Below I_P, the saturable trace (T_OA > 1) shows no net 2PA loss, so the density there is not constrained. In other words, the data are compatible with n ≫ n_M above I_P and say nothing about n below it. The equation I_P ⇔ n_M is therefore not derived, and the paper's own numbers cannot satisfy it as stated. These estimates assume the beam intensity at the film equals I0 and that absorbed photons create pairs.

**Alternatives.** If the effective two-photon absorption is as small as 1 cm/GW, the paper's β is not the relevant parameter; if it is as large as reported, n_M is exceeded at lower intensities than I_P.

**Standard practice.** An absorbed-fluence estimate of density with its uncertainty (P-4, P-28), as done in [C-009].

**Strongest reading.** At the highest intensities the density is plausibly above 10¹⁹ cm⁻³; where I_P lies in density is unknown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: p. 12; SI Table 1; Fig. 2c; C-009
- **Would settle it:** the absorbed energy density in the film at each intensity, from the measured transmittance, reflectance and thickness, with its uncertainty and an independent check of the intensity scale.
- **Summary:** no density is estimated; with the paper's β the Mott density would already be exceeded at much lower intensities, with a small β the threshold would be unrelated to I_P.

### E-03: "Our observations clearly reflect an intensity-driven Mott-like transition"

**Claim (verbatim).** "Our observations clearly reflect an intensity-driven Mott-like transition from an exciton-dominated regime to an optically-induced dense electron-hole plasma phase." (p. 13)

**Internal evidence.** The paper offers three observables that change near 90–127 GW/cm²: the OA response (B-03 to B-05), the sign of n2 (C-03), and t2 and A2 in TA (D-02, D-06). Against the claim:

1. *No direct signature of exciton ionization.* None of the data show the exciton resonance disappearing, broadening or the gap renormalizing as a function of intensity. The TA spectra in SI Fig. S4a are the only spectral data; at 76–127 GW/cm² they are within about ±1 of zero on a scale reaching −15, and at 190.9 and 254.7 GW/cm² they show a negative band near 515 nm with positive wings, a shape of a shifted or broadened line, that is not analysed. The paper has no density estimate (E-02).
2. *No feature at I_P.* Fig. 3b is one straight line through all ten points with the sign change at its zero (C-05); the slope shows no kink. Kappei et al. [C-005] identify the exciton Mott transition by spectra and find that it "occurs gradually between 1 × 10¹⁰ and 1 × 10¹¹ cm⁻²" with coexistence of excitons and free pairs; the paper treats a zero crossing as a "clear phase transition".
3. *The response depends on I0, not on the local intensity* (B-04): a spot sweeping through 36–73 GW/cm² in a 100 or 125 GW/cm² scan does not show the saturable response seen at those intensities in lower-I0 scans, and the model coefficients differ from scan to scan (SI Table 1).
4. *Ordinary alternatives are not excluded:* competing negative and positive higher-order terms (C-05, C-07), accumulated heating at 100 kHz (C-02), 2PA followed by free-carrier absorption (B-05), changes to the film at tens of mJ/cm² (my estimate: peak fluence 7 to 46 mJ/cm² for 18 to 125 GW/cm² at 370 fs; no damage or reversibility test is shown, F-01).
5. *Different intensity scales* in the two experiments (D-08).

**Literature.** The earlier report with this phenomenology [14] used wavelength tuning of single crystals (abstract only, C-001); no source in the paper reports intensity-driven sign change of n2 in the film.

**Standard practice.** Carrier density plus a spectral signature (P-29), and exclusion of thermal and higher-order terms by measurement (P-8).

**Strongest reading.** At 1030 nm the film's open-aperture transmittance, the sign of its closed-aperture response and the slow TA decay all change qualitatively between about 90 and 127 GW/cm². The data are compatible with a change of regime at high excitation density; they do not show that it is an exciton Mott transition.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. 2a, 3b, 4b–c; SI Fig. S4a; SI Table 1; C-005
- **Would settle it:** the carrier density at each intensity and the intensity-dependent absorption and TA spectra of the exciton line (peak position, width, area), together with a repetition-rate and reversibility test.
- **Summary:** three observables change near 90–127 GW/cm², but no density or exciton spectral signature ties this to a Mott transition and alternatives are untested.

### E-04: "A long-lived charge carrier population above the estimated Mott density"

**Claim (verbatim).** "This reveals a long-lived charge carrier population above the estimated Mott density, reflecting a clear phase transition from an exciton-dominated regime to a dense electron-hole plasma regime." (Abstract)

**Internal evidence.** The fitted t2 of 340–500 ps at 127–255 GW/cm² (D-02) is the "long-lived population". That it is a population of free carriers (D-05), and that it lies above the Mott density (E-02), are both unsupported; the dynamics are also measured at a different set of intensities from those of the Z-scan (D-08). A "clear phase transition" would also need a threshold that the TA data, with two points below and three above and none between 95.5 and 127.3 GW/cm², cannot locate.

**Alternatives.** See E-03 and D-05.

**Strongest reading.** At the three highest TA intensities the slow TA component has a fitted lifetime of several hundred ps, ten times longer than at the two lowest.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02, D-05
- **Basis:** paper: Fig. 4b–c; SI Table 2
- **Would settle it:** as for D-05 and E-02: carrier density at each TA intensity, a finer intensity series and the spectral identification of the slow signal.
- **Summary:** a longer fitted t2 is shown at three high intensities; its free-carrier nature and the Mott density are assumed.

### E-05: Sign change of n2 as "direct evidence"

**Claim (verbatim).** "The closed-aperture Z-scan data show a remarkable intensity-dependent switching of nonlinear refraction from self-defocusing at low intensities to self-focusing at high intensities – a direct evidence of the intensity-driven Mott-like transition." (p. 5)

**Internal evidence.** The switching of the sign is observed (C-03). Calling it direct evidence of a Mott transition needs a link from the sign of n2 to exciton ionization. The link offered is the qualitative argument of p. 10–11 (C-06, C-07), which is not quantified; and the reference that reports a Mott transition near the exciton resonance, [14], did so with wavelength tuning (abstract only). A single straight line through zero (Fig. 3b) is what a sum of a negative first-order and a positive higher-order term gives (C-05).

**Strongest reading.** The sign of the closed-aperture response of the film reverses with increasing intensity; whether that is associated with exciton ionization is not tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-07
- **Basis:** paper: Fig. 3b; p. 10–11; C-001
- **Would settle it:** a measurement of a spectral signature of exciton screening in the same intensity range (see E-03).
- **Summary:** the sign reversal is observed; nothing links it specifically to a Mott transition.

### E-06: SA→RSA "suggesting" a Mott-like transition

**Check.** The statement is hedged ("suggesting"). The switch from a transmission maximum to a minimum is observed (B-03, B-04). It is not specific to a Mott transition; saturation of a loss followed by a higher-order absorption gives it (B-05). Fair as a suggestion; it does not constitute evidence on its own.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** the SA→RSA change is seen; it is not diagnostic of a Mott transition.

### E-07: Screening and bandgap renormalization "drive the Mott-like transition" [14, 39]

**Claim (verbatim).** "strong dipolar screening and phase-space filling set in, leading to a renormalization (reduction) of the excitonic bandgap – a phenomenon that concomitantly drives the Mott-like transition to an optically-induced" (p. 8–9)

**Check.** Ref [39] (Gong et al.) was read in full by search (C-006): its "Mott" is the Mott–Ioffe–Regel criterion for exciton transport; it has no section on screening, phase-space filling or gap renormalization, and contains no density-driven exciton Mott transition. Ref [14] was read at abstract level only (C-001) and does report a Mott transition near the exciton resonance. The statement is therefore supported by [14] at most, and not by [39].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-001
- **Summary:** [39] concerns the Mott–Ioffe–Regel mobility limit, not density-driven exciton ionization; [14] unread beyond its abstract.

### E-08: "Characteristic of the Mott-like transition ... reported earlier [14]"

**Check.** The abstract of [14] (C-001) reports a Mott transition near the exciton resonance of the thinnest quantum-well RPPs and "different nonlinear functionalities across the excitation spectrum". Whether the earlier work ties the Mott transition to a sign change of n2 could not be read. The paper's own sentence is qualified by "using wavelength tuning", which the abstract supports.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-001
- **Summary:** [14] supports a Mott transition near resonance with wavelength tuning; the link to the sign of n2 is not confirmable from the abstract.

## Group E summary

- Verdicts: 0 Supported, 7 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02 (D-05, E-03, E-04, F-01)
- Registry changes made in this phase: none
