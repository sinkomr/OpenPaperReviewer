# Group C: Sub-gap (2PA) photocurrent and excitonic peaks

Passages re-read: Sec. II.E (p. 2), Sec. III.C (pp. 4–5), Table II (p. 5), Fig. 2 (p. 5, cropped at 300 dpi), Fig. A5 (p. 11, cropped at 400 dpi), Fig. A1 (p. 7), Sec. IV (p. 7).

Values used below come from tracing the curves in Fig. 2a and Fig. A5 pixel by pixel (work-folder crops). Reading uncertainties: ±0.005 eV and ±0.1 nA/W for Fig. 2a; ±2 nm and ±10% in power for Fig. A5.

| Photon energy (eV) | Laser power, Fig. A5 (mW) | PR, Fig. 2a (nA/W) | Implied current I = PR × P (pA) |
|---|---|---|---|
| 1.154 (peak 1) | 0.45 (minimum at 1.156 eV, 1073 nm) | 2.0–3.0 | 0.9–1.3 |
| 1.190 | 5.0 (local maximum) | 0.34 | 1.7 |
| 1.224 (peak 2) | 0.96 (minimum at 1.227 eV, 1010 nm) | 0.7–1.2 | 0.7–1.1 |
| 1.265 | 7.3 (local maximum) | 0.32 | 2.3 |
| 1.313 (peak 3) | 2.7 (minimum at 1.322 eV, 938 nm) | 0.5–0.9 | 1.4–2.4 |
| 1.404 (peak 4) | 20.5 (step/dip at 1.405 eV, 882 nm) | 0.38–0.44 | 7.8 |
| 1.49 (peak 5) | 30.3 (between dips at 1.480 and 1.511 eV) | 0.5 | 15.5 |

### C-01: Measurable PR down to 1.15 eV

**Check.** Fig. 2a has data from 1.145 eV upward. The PR at the long-wavelength end is the spike of peak 1, at the laser's power minimum (0.45 mW). The implied current there is ≈1 pA (table), against dark-current oscillations of ≈100 pA at the 3 V operating point (Fig. 1b). How the dark current was subtracted is not stated (P-23, P-25). A sub-gap photocurrent of ≈1–20 pA across 1.15–1.8 eV is reported. Its value at 1.15 eV is the least secure point in the spectrum.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, p. 5; Fig. A5, p. 11; Fig. 1b, p. 3
- **Would settle it:** raw photocurrent with light on and off at each wavelength, with the dark baseline.
- **Summary:** Sub-gap photocurrent is reported, but at 1.15 eV it is ≈1 pA at the laser's power minimum, with dark handling unstated.

### C-02: 2PA-induced photocurrents

**Claim (verbatim).** "two-photon absorption (2PA) induced photocurrents in CuScP2S6" (Abstract; also Sec. IV)

**Internal evidence.** Only the spectrum (Fig. 2a) is offered. No intensity dependence of the NIR photocurrent is shown, which is the standard test for the order of an absorption process (P-24). The paper's own numbers allow a partial test. Across the laser's power dips, where β should not change by orders of magnitude over ≈0.04 eV, the implied current hardly changes. From 1.190 to 1.224 eV, power falls 5.2× and current falls 1.9× (1.5–2.5×). From 1.265 to 1.313 eV, power falls 2.7× and current falls 1.2× (1.0–1.7×). Calculation: the local exponents ln(I ratio)/ln(P ratio) are 0.39 (0.24–0.56) and 0.22 (−0.04 to 0.55). For 2PA the exponent is 2, so the current should fall 27× and 7×. Over the whole range 1.154–1.46 eV, power rises 69× and current rises 14× (exponent ≈0.6), although 2PA strength normally falls, not rises, toward the 2PA edge near 2.3 eV total energy.

**Literature.** Wang et al. [C-007] identify 2PA photocurrent in wide-gap detectors by its "nearly perfect quadratic dependence on excitation intensity". They show that impurity bands change the exponent (2.9–3.7 in GaN; 1.4 for a sub-quadratic channel), so the exponent is the diagnostic. The paper's own text concedes that the 1.15 eV feature "could in fact be due to 1PA photocurrent associated with some large Eb exciton or deep level defect assisted transition" (p. 5).

**Alternatives.** (i) Defect-assisted 1PA. The paper reports strong sub-gap states (PL at 1.32 and 2.01 eV, B-07; a ΔR/R edge at 1.15 eV, p. 5). Sub-gap 1PA of order nA/W would be invisible on the µA/W 1PA scale used to argue a 2.2 eV cut-off (C-03). (ii) A power-independent offset, such as residual dark current, would give exactly the sublinear exponents computed above. Nothing in the paper excludes either.

**Order of magnitude (calculation).** At 1 mW average power, 80 MHz, 140 fs and a 1 µm spot radius (assumed; not given), the peak intensity is ≈3 GW/cm². With β = 1–10 cm/GW (assumed, typical of wide-gap semiconductors) and d = 200 nm, the fraction absorbed by 2PA is βId ≈ 6×10⁻⁵–6×10⁻⁴. With a per-absorbed-watt responsivity of order 10 µA/W (from the µA/W 1PA response), the current is ≈0.6–6 pA. So the magnitude alone fits 2PA within the large uncertainties of these assumptions. It is the power scaling that does not fit.

**Standard practice.** P-24 (intensity dependence) is the needed control, not an optional one.

**Strongest reading.** The lateral device gives a sub-gap photocurrent of ≈1–25 pA under 680–1080 nm femtosecond excitation. Its order (1PA via defects, 2PA, or an offset) is not established, and the scaling of the paper's own current with laser power across the spectrum is P^0.6 or weaker, far from P².

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** C-03
- **Basis:** paper: Fig. 2a, p. 5; Fig. A5, p. 11; Sec. III.C, p. 5; C-007
- **Would settle it:** photocurrent against average power on log–log axes at several NIR wavelengths, at a peak and off a peak, giving the exponent.
- **Summary:** Sub-gap photocurrent is shown, but it is not shown to be 2PA, and the paper's own currents scale as P^0.6 or less, not P².

### C-03: Consistent with the 1PA cut-off at ≈2.2 eV

**Check.** The 1PA PR is plotted in µA/W, the 2PA PR in nA/W (Fig. 2a; dual axes). A 1PA "cut-off" at 2.2 eV on the µA/W scale bounds sub-gap 1PA only to ≲0.05 µA/W (my reading of the Fig. 1a baseline scatter), which is ≈50 nA/W. That is more than ten times the whole 2PA PR signal (0.3–3 nA/W). So the 1PA spectrum shown cannot exclude a sub-gap 1PA contribution at the level of the NIR signal. Also, 1PA and the NIR measurement used very different intensities.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a, p. 5; Fig. 1a bottom, p. 3
- **Would settle it:** sub-gap 1PA photoresponsivity measured with a CW source at nA/W sensitivity.
- **Summary:** The µA/W-scale 1PA cut-off cannot exclude sub-gap 1PA at the nA/W level of the NIR signal.

### C-04: Narrow peaks arise from exciton transitions

**Claim (verbatim).** "The narrow linewidth and proximity of these peaks to the band edge is consistent with them arising from exciton transitions (Figure 2b)." (Sec. III.C, p. 5)

**Internal evidence.** The three strong peaks lie at the three deep minima of the laser power spectrum used for normalization. Peak 1 is at 1.154 eV and the minimum at 1.156 eV. Peak 2 is at 1.224 eV and the minimum at 1.227 eV. Peak 3 is at 1.313 eV and the minimum at 1.322 eV. All three agree within 0.01 eV, comparable to the 2 nm (≈0.002–0.003 eV) step and my reading uncertainty. Peak 4 (1.404 eV) sits at a smaller dip or step at 1.405 eV, and peak 5 (1.49 eV) between dips at 1.480 and 1.511 eV. The table above shows the implied photocurrent has no peak at these energies (0.7–1.3 pA at peaks 1 and 2 and 1.4–2.4 pA at peak 3, against 1.7–2.3 pA at the neighbouring power maxima). For any process with I ∝ Pⁿ and n ≥ 1, PR = I/P ∝ P^(n−1) cannot rise where P falls. For 2PA (n = 2) the PR should dip at each power minimum. The observed PR rises there. Peak 1 lies about three 2 nm steps from the 1080 nm end of the scan, at the laser's tuning edge. The "narrow linewidth" (≈0.01–0.02 eV) matches the width of the power dips.

**Literature.** C-007 (order of process from intensity dependence) applies. No outside source is needed for the normalization argument, which follows from the paper's Fig. 2a and Fig. A5.

**Alternatives.** A power-independent background current (dark-current residue, ≈1 pA against a ≈100 pA oscillating dark current, Fig. 1b), or a strongly sublinear process, divided by a dipping power gives peaks at the dips. Coincident sample resonances at all three deep dips are possible in principle, but each would have to fall within ≈0.01 eV of a laser power minimum.

**Standard practice.** P-25 (normalization artefacts) and P-11 (robustness): spectra taken at constant power (attenuating the laser to a fixed level), or the raw current shown beside the power, would decide the point.

**Strongest reading.** The PR spectrum shows sharp features at the energies where the normalizing laser power is smallest. The paper's own data show those features are not peaks in photocurrent. They are not evidence of excitonic transitions. The paper itself says it "cannot conclusively determine the exact origins of peaks 1-5" (p. 5), but the abstract and conclusions state the excitonic origin without that caveat (C-09, C-10), so the limitation is not respected there.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2a, p. 5; Fig. A5, p. 11; Table II, p. 5
- **Would settle it:** a repeat of the NIR spectrum at constant average power at the sample, with the raw photocurrent shown.
- **Summary:** Peaks 1–3 sit within 0.01 eV of laser power minima where implied current shows no peak: a normalization artefact, not resonances.

### C-05: Even spacing means phonon side bands

**Claim (verbatim).** "the center E ph ’s associated with these peaks are approximately evenly spaced leading to a linear relationship between their assigned number and center E ph which is consistent with the peaks arising from multiple higher order phonon side band transitions (Figure 2c)." (Sec. III.C, p. 5)

**Internal evidence.** Spacings in photon energy are 0.08, 0.08, 0.09 and 0.09 eV (Table II). They reproduce the spacing of the laser power minima at 1.156, 1.227 and 1.322 eV (0.071 and 0.095 eV) only roughly. The peaks are not photocurrent maxima (C-04). Independently of C-04: in 2PA the excitation energy is 2ħω, so phonon replicas of a 2PA-excited state are spaced by ħΩ in total energy, i.e. ħΩ/2 in photon energy. Table II's own total-energy column (2.30, 2.46, 2.62, 2.80, 2.98 eV) gives spacings of 0.16–0.18 eV. Under the paper's 2PA picture that is the phonon energy, and see C-07 for why no such phonon exists.

**Literature.** None needed: kinematics of a two-photon process.

**Alternatives.** Coincidence with the spacing of the power dips (C-04).

**Standard practice.** P-15.

**Strongest reading.** Five features at roughly even spacing in photon energy are reported. A phonon progression is inconsistent with the paper's own total-energy column, and the features are not photocurrent peaks.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Table II, p. 5; Fig. 2c, p. 5; Fig. A1, p. 7; Fig. A5, p. 11
- **Would settle it:** a constant-power NIR spectrum; if peaks survived, their spacing in total energy compared with the Raman phonon energies.
- **Summary:** In 2PA the side-band spacing in total energy is twice 85 meV, and the peaks themselves track the laser power dips.

### C-06: Fitted slope 85.4 ± 2.2 meV

**Check.** Recomputed from Table II (1.15, 1.23, 1.31, 1.40, 1.49 eV against 1–5): least-squares slope 85.0 meV, standard error 1.5 meV. Calculation: Σ(x−x̄)y = 0.85 eV, Σ(x−x̄)² = 10, residual s = 4.8 meV with 3 degrees of freedom. This agrees with 85.4 ± 2.2 meV within rounding of the tabulated energies. The arithmetic is right; what the slope means is judged in C-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table II, p. 5; Fig. 2c, p. 5
- **Summary:** The slope recomputes to 85.0 ± 1.5 meV from Table II, consistent with the stated value.

### C-07: The slope is the phonon energy

**Claim (verbatim).** "which corresponds to the energy of the involved phonon modes." (Sec. III.C, p. 5)

**Internal evidence.** Calculation: 85.4 meV = 689 cm⁻¹, using 1 meV = 8.0655 cm⁻¹. Under the paper's 2PA attribution the replica spacing in total transition energy is 2 × 85.4 = 171 meV = 1378 cm⁻¹ (C-05). The Raman spectrum (Fig. A1) ends at 700 cm⁻¹, and its highest mode is the ν-PS3 group near 550–620 cm⁻¹ (68–77 meV). No mode at 689 cm⁻¹ is shown, and a 1378 cm⁻¹ fundamental is far above the vibrational range of a P2S6 framework compound, where the highest P–S stretching modes in Fig. A1 lie near 600 cm⁻¹. Neither reading of the slope matches a phonon the paper reports.

**Literature.** None opened; the comparison is with the paper's own Raman spectrum.

**Alternatives.** The 85 meV spacing reflects the laser power dips (C-04).

**Standard practice.** P-15: a derived phonon energy compared with the measured phonon spectrum.

**Strongest reading.** The slope is 85 meV in photon energy. It does not correspond to a phonon that the paper's Raman spectrum shows, at either 85 or 171 meV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table II, p. 5; Fig. A1, p. 7
- **Would settle it:** a Raman/IR spectrum to 1500 cm⁻¹ and an explicit statement of whether the spacing is meant in photon or total energy.
- **Summary:** Under 2PA the spacing is 171 meV (1378 cm⁻¹); Raman shows no mode above ≈620 cm⁻¹, so it is no phonon.

### C-08: Exciton binding energy ≈50 meV

**Check.** Calculation: DB1 is at 2.33–2.38 eV (Table I) and peak 1 at 2.30 eV total energy (Table II), so Eb = 30–80 meV, consistent with "≈50 meV" as arithmetic. But the value rests on peak 1 being an exciton (C-04), and peak 1 lies within three scan steps of the 1080 nm end of the scan, at the laser's power minimum. No uncertainty is propagated (P-4). The paper offers the value only as what "may be a more likely explanation" and says it "cannot conclusively determine the exact origins of peaks 1-5" (p. 5); the abstract and conclusions (Sec. IV, p. 7) do not use the binding energy, so this is a stated limitation that the conclusions do not rely on (severity lowered from Major in Phase 7).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Table I, p. 4; Table II, p. 5; Fig. A5, p. 11
- **Would settle it:** a constant-power NIR spectrum extending below 1.15 eV, showing whether peak 1 is a resonance.
- **Summary:** Eb ≈ 50 meV follows arithmetically, but only if peak 1 is an exciton, which the normalization artefact undermines.

### C-09: Sub-band gap multiphoton excitonic transitions (abstract)

**Claim (verbatim).** "sub-band gap multiphoton excitonic transitions" (Abstract)

**Internal evidence.** The only evidence is peaks 1–5 of Fig. 2a. These coincide with the laser power minima and are not photocurrent maxima (C-04). Their spacing does not match the paper's phonons (C-05, C-07). The multiphoton order of the sub-gap signal is not shown (C-02). The body hedges ("cannot conclusively determine the exact origins of peaks 1-5", p. 5); the abstract does not.

**Literature.** C-007 on the intensity test.

**Alternatives.** Normalization artefact; defect-assisted 1PA (C-02, C-04).

**Standard practice.** P-12, P-14: a tier-3 spectroscopic claim needs the features to survive normalization checks and an intensity test.

**Strongest reading.** Sub-gap photocurrent of undetermined order. No excitonic transition is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-04, C-07
- **Basis:** paper: Fig. 2a, p. 5; Fig. A5, p. 11; Table II, p. 5
- **Would settle it:** a constant-power NIR photocurrent spectrum with intensity exponents at the putative peaks.
- **Summary:** The abstract's excitonic transitions rest only on PR peaks that track laser power minima.

### C-10: Sharp excitonic 2PA peaks separated by 85 meV, phonon-mediated (conclusions)

**Claim (verbatim).** "a series of sharp excitonic 2PA PR peaks separated by 85 meV indicative of phonon-mediated transitions." (Sec. IV, p. 7)

**Internal evidence.** As for C-09, with the specific phonon reading that C-07 finds inconsistent with the paper's own Table II and Raman spectrum. The conclusions drop the body's caveat.

**Literature.** None beyond C-007.

**Alternatives.** As C-04.

**Standard practice.** P-14.

**Strongest reading.** The PR spectrum has sharp features spaced ≈85 meV in photon energy, located at laser power minima. Neither "excitonic" nor "phonon-mediated" is supported, and the phonon reading is contradicted by the paper's own data.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Table II, p. 5; Fig. A1, p. 7; Fig. 2a, p. 5; Fig. A5, p. 11
- **Would settle it:** as C-09.
- **Summary:** The 85 meV "phonon" spacing conflicts with Table II and Raman, and the peaks track laser power minima.

### C-11: Secondary 2PA edge at ≈3.0 eV

**Check.** The 2PA PR rises from ≈0.5 nA/W at 1.5 eV to beyond 3.5 nA/W at ≈1.8 eV (total 3.0–3.6 eV), and the implied current rises from ≈16 to ≈24 pA while power falls from 30 to 12 mW (table, calculation). That is a real spectral increase in response, in the IB1 region (3.35–3.4 eV). Its assignment to enhanced 2PA depends on the unshown order of the process (C-02). Defect- or tail-assisted 1PA near 1.6–1.8 eV is not excluded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 2a, p. 5; Fig. A5, p. 11
- **Would settle it:** the intensity exponent of the photocurrent at 1.7 eV photon energy.
- **Summary:** Response does rise above ≈1.6 eV, but attributing it to 2PA needs the missing intensity test.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02 (F-01, F-02, F-04)
- Registry changes made in this phase: none
