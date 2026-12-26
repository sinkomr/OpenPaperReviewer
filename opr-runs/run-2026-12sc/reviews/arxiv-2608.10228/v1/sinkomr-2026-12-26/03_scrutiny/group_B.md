# Group B: Spectroscopy and orbital assignment

### B-01: XAS matches literature

**Check.** Fig. 2a shows a prepeak near 528.7 eV in both polarizations and a shoulder near 529.3 eV for E∥c, as in Nücker et al. [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a; C-001
- **Summary:** The spectra show the expected features.

### B-02: Literature assignment

**Check.** Nücker et al. assign the higher-energy E∥c weight mainly to leg O(1) 2pz [C-001]. The energies are quoted as 528.7/529.3 here and 528.9/529.5 on pp. 8-10.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The cited source gives this assignment.

### B-03: Polarization contrast at 528.4 eV

**Check.** Fig. 2a bottom gives about 0.0098 (E∥c) against 0.0025-0.003 (E∥a) at 528.4 eV. At 528.85 eV the two are comparable, so the contrast is specific to the low-energy side.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c,d; Fig. 2a
- **Summary:** The maps and profiles show the contrast at this energy.

### B-04: RSXS identifies O(2) 2pz

**Claim (verbatim).** "A previously unobserved resonance at 528.4 eV can be distinguished, and its polarization dependence identifies it with a resonant excitation into O(2) 2pz orbitals." (p. 8; abstract: 'Polarization-resolved RSXS uniquely identifies this orbital assignment')

**Internal evidence.** E∥c gives one maximum at 528.4 eV with a shoulder; the 528.4 eV feature is clearest in a difference of two intensities (maximum at 528.3 eV). E∥c excites p_c on every oxygen: O(c), O(1) and O(2) (Fig. 1a). Polarization therefore fixes a direction, not a site. The site comes from eliminating other sites by energy.

**Literature.** Nücker et al. assign E∥c ladder weight to leg O(1) [C-001]. Rusydi et al. fit rung-oxygen weight in E∥a, about 0.2 eV above the chain peak [C-002]; their model, like Nücker et al.'s leg assignment, admits only σ-type orbitals, so neither analysis tests a c-oriented rung orbital. Resonant profiles of charge order need not peak where absorption features do [C-012].

**Alternatives.** (i) Coherent interference of several form factors or an energy-shift modulation. (ii) Division by absorption, which favours the rising edge. (iii) Inequivalent chain oxygens of the modulated chain. (iv) A structural modulation seen through anisotropic oxygen form factors. None is modelled or excluded.

**Standard practice.** Absorption correction and a calculated profile are expected (P-14); neither appears. A difference of intensities is not an orbital projection, since RSXS intensity is the square of a summed amplitude.

**Strongest reading.** A resonance of this reflection with mainly c-polarized O 2p character peaks near 528.3-528.4 eV.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, Fig. 2a; C-001; C-002; C-012
- **Would settle it:** Absorption-corrected profiles fitted with site-resolved scattering tensors, or a site-selective probe such as 17O NMR.
- **Summary:** Polarization selects p_c, not the rung site; ordinary line-shape effects are not excluded.

### B-05: 528.4 eV is below half maximum

**Claim (verbatim).** "an energy located on the low-energy flank of the 528.9 eV XAS peak, where the spectral weight has already fallen below half of its maximum" (p. 8)

**Internal evidence.** Read from Fig. 2a at 600 dpi (± 0.001): at 528.4 eV E∥c is 0.088, pre-edge baseline 0.066, peak 0.099: (0.088 − 0.066)/(0.099 − 0.066) = 0.66. E∥a gives (0.092 − 0.067)/(0.105 − 0.067) = 0.66. From zero the fraction is 0.88. Half height is reached near 528.33 eV. At 528.3 eV, where Fig. 2a draws its guide line and the difference curve peaks, E∥c is about 0.081, or 0.45 of peak height. The XAS peak is at 528.7 eV, not 528.9 eV.

**Literature.** Not needed.

**Alternatives.** A different energy calibration between the two panels would need to be stated.

**Standard practice.** Calibration is not described (P-4).

**Strongest reading.** 528.4 eV lies on the rising edge about 0.3 eV below the XAS maximum, at about two thirds of its height. The displacement, which is what later claims use, stands, so the error needs a correction only.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** A table of XAS values and the energy calibration used.
- **Summary:** Figure 2a shows about 66 % of peak height at 528.4 eV, not less than half; the resonance is still displaced from the absorption maximum.

### B-06: Distinct local environment

**Claim (verbatim).** "This displaced resonance shows that the underlying charge order arises from a distinct local electronic environment, rather than from a spatial modulation of the average doped-hole density." (p. 8-9)

**Internal evidence.** The only evidence is that the RSXS maximum is about 0.3 eV below the XAS maximum (B-05).

**Literature.** Energy-shift modulations give resonance profiles that do not follow absorption peaks [C-012]; absorption enters the measured intensity [C-013].

**Alternatives.** Interference, self-absorption, or a spatial modulation of transition energies.

**Standard practice.** A profile calculation (P-14).

**Strongest reading.** The resonance maximum differs from the absorption maximum.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-012; C-013
- **Would settle it:** Model the profile from measured optical constants.
- **Summary:** A shifted resonance maximum has ordinary explanations that were not tested.

### B-07: Invisible to XAS

**Claim (verbatim).** "Owing to the low hole concentration in the ladders, this minority state remains largely invisible to site-averaged probes such as XAS" (p. 9)

**Internal evidence.** No XAS decomposition is given. Page 9 then says this channel holds essentially all ladder holes, while p. 7 shows a ladder prepeak assigned to O(1).

**Literature.** Nücker et al. see about one ladder hole per formula unit in the XAS itself [C-001]. They also note that rung-oxygen holes, if present, might absorb near the chain peak, and expect that effect to be small.

**Alternatives.** If the ladder holes are visible in XAS at 529.3 eV, they are not the 528.4 eV state.

**Standard practice.** An XAS fit with a 528.4 eV component.

**Strongest reading.** No separate 528.4 eV XAS feature is visible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7, p. 9; C-001
- **Would settle it:** Fit the polarized XAS with the proposed component and report its weight.
- **Summary:** If all ladder holes sit in this state, XAS counts them; the paper's XAS places ladder holes elsewhere.

### B-08: Only in E∥c

**Check.** E∥a shows a single maximum at 528.85 eV and no separate feature at 528.4 eV; its intensity there is the flank of the chain peak.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** No distinct 528.4 eV feature appears for E∥a.

### B-09: Contrast not geometric

**Claim (verbatim).** "since both polarizations sample the same reflection Q from the same ordered domain with a similar geometric factor, the observed polarization contrast is intrinsic to the orbital channel rather than to scattering geometry." (p. 9)

**Internal evidence.** Calculation: λ = 12398/528.4 = 23.46 Å, |Q| = 0.524 Å⁻¹, so θ_B = 77.8° and Q is 26.0° from b: incidence 104° and exit 52° from the surface. For a diagonal c-c tensor element with unanalysed exit beam, the E∥c geometric intensity factor is (cos14° cos38°)² ≈ 0.58 against 1 for a-a.

**Literature.** Achkar et al. correct π and σ intensities for geometry and absorption [C-013].

**Alternatives.** Geometry lowers E∥c relative to E∥a (before any b-b term), so it cannot create the observed excess. Absorption differences are not addressed.

**Standard practice.** State the factors (P-15).

**Strongest reading.** The contrast is not produced by geometry.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, p. 9; C-013
- **Would settle it:** State geometric and absorption factors.
- **Summary:** The factors are not similar, though the difference works against the observed contrast.

### B-10: Only remaining assignment

**Claim (verbatim).** "the only remaining assignment for the third resonance, at ϵ2z = 528.4 eV, is the O(2) 1s → 2pz transition into the non-bonding, in-plane π orbital of the rung oxygen" (p. 9)

**Internal evidence.** The elimination assumes each of three sites gives one c-polarized resonance energy and that the three fitted components are three transitions. The modulated chains and ladders have many inequivalent oxygens.

**Literature.** Rusydi et al. fit the same compound with O(c), leg and rung sites within a Zhang-Rice model that by construction gives the rung oxygen only E∥a weight [C-002]; this is an assumption of the fit, not a test of rung p_c.

**Alternatives.** Chain oxygen in a second environment; line-shape effects (B-04).

**Standard practice.** A calculation of the O 1s edge energies for the sites (P-16).

**Strongest reading.** A 528.4 eV component is not explained by the two assignments quoted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: p. 9; C-002
- **Would settle it:** Site-resolved edge calculation or a second reflection with different site structure factors.
- **Summary:** Elimination fails because other origins of a third feature exist and are untested.

### B-11: No σ-bonded holes left

**Claim (verbatim).** "With the ordering wavevector fixing approximately one hole per ladder supercell [36, 37, 40], this channel accounts for essentially all the ladder holes, leaving none for a σ-bonded singlet." (p. 9)

**Internal evidence.** RSXS intensity is not converted to a hole number. The paper's own XAS assigns the ladder prepeak to O(1) 2pz (B-02), and its fit keeps an O(1) component at 529.5 eV. O(1) 2pz points along the leg toward Cu: it is a σ orbital (Fig. 1a).

**Literature.** The cited Ref. [37] finds about one ladder hole per formula unit 'in O 2p orbitals oriented along the c axis on the legs' [C-001], i.e. σ-bonded. A later reanalysis finds more ladder holes, fitted with Zhang-Rice orbitals [C-002].

**Reply open to the authors.** Ref. [37] assigns the E∥c ladder weight to the legs on the premise that only σ orbitals contribute there, so it did not test rung p_c. But the paper itself adopts that assignment (p. 7, B-02) and fits an O(1) component at 529.5 eV: ladder hole weight outside the 528.4 eV channel. The reply therefore does not rescue the claim as written, though it keeps confidence at Medium.

**Alternatives.** A wavevector does not count holes without a model of the ordering.

**Standard practice.** Quantitative XAS or a scattering amplitude calibration.

**Strongest reading.** The reflection's period does not by itself say where the ladder holes are.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 7, Fig. 1a; C-001; C-002
- **Would settle it:** Quantitative polarized XAS showing no leg σ weight in the ladder.
- **Summary:** The cited source puts the one ladder hole in leg σ orbitals, not on the rung.

### B-12: Cu L-edge resonance

**Check.** The E∥a profile peaks at 934.3 eV, on the L′3/2 ligand-hole satellite, with little weight at 932.6 eV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Fig. 2b shows the satellite dominating.

### B-13: Consistent with σ oxygen states

**Check.** The Cu satellite reflects ligand holes hybridized with Cu 3d, and O-edge intensity extends over the prepeaks. This supports a σ-hole part of the modulation, which cuts against the exclusion in F-11.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b
- **Summary:** The statement follows, and it implies σ-bonded ligand holes take part.

### B-14: Cu polarization is geometric

**Check.** At 934.3 eV the same construction gives θ_B ≈ 34° and incidence near 7.5° or 60°. At 7.5° the horizontal polarization has about sin²7.5° ≈ 2 % of its intensity along c, so the statement is plausible; the detailed correction is in the SI.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 9, Fig. 2b
- **Summary:** An estimate agrees with the stated cause.

### B-15: Three-peak decomposition

**Claim (verbatim).** "spectra were decomposed following the observation of three distinct peaks in the resonance profile at 10 K (see Fig. 2a, bottom; a detailed spectroscopic analysis is provided in SI)." (p. 9-10)

**Internal evidence.** Fig. 2a bottom shows one maximum per polarization, a shoulder for E∥c and a two-peaked difference curve, not three distinct peaks. Positions are fixed; widths, residuals and errors are not given.

**Literature.** Resonant scattering adds amplitudes before squaring [C-012], [C-013].

**Alternatives.** Other numbers of components, free positions or a coherent model could fit as well.

**Standard practice.** Robustness to fit choices (P-8).

**Strongest reading.** Gaussians give an empirical description of the profile.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-012
- **Would settle it:** Show residuals, alternative fits and a coherent-amplitude fit.
- **Summary:** Three distinct peaks are not visible, and an incoherent Gaussian sum is not a scattering model.

## Group B summary

- Verdicts: 7 Supported, 1 Partially Supported, 5 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-11, B-15
- Registry changes made in this phase: none
