# Scrutiny, group C: Phonon spectroscopy and simulation

### C-01: model, Sec. 2.1, p.4

**Claim (verbatim).** "Below 60 meV, the overlap factors of Si with β-Ga2O3 and SiC reached 41.5% and 33.0%, respectively, both exceeding that of the direct β-Ga2O3/SiC interface" (Sec. 2.1, p.4; Fig. 1c)

**Internal evidence.** Inset values 41.5, 33.0, 31.3. The curves at 120 meV read ≈43 (Si/Ga2O3), 38.5 (SiC/Ga2O3) and 34.5 (Si/SiC), so the Si/SiC advantage reverses. Overlap is not defined in the paper.

**Alternatives.** The advantage depends on the chosen cutoff.

**Standard practice.** Define the overlap and justify the cutoff (P-6).

**Strongest reading.** Below 60 meV Si overlaps Ga2O3 clearly better than SiC does, and SiC marginally better (1.7 points).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Would settle it:** Overlap definition and its value against cutoff, or a transmission calculation.
- **Summary:** True at the 60 meV cut (33.0 vs 31.3); over the full range Si/SiC is below the direct pair.

### C-02: observation, Sec. 2.3, p.6

**Check.** Fig. 3b: bulk Ga2O3 peak ≈31 meV, interface peak ≈21.5 meV (±1 meV).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b
- **Summary:** Peak moves from about 31 to 21.5 meV in the figure.

### C-03: interpretation, Sec. 2.3, p.6

**Claim (verbatim).** "this softening is attributed mainly to the tensile lattice expansion previously identified near the interface" (Sec. 2.3, p.6)

**Internal evidence.** Shift: (31−21.5)/31 ≈ 30%. A Grüneisen estimate Δω/ω ≈ −γ ΔV/V, with γ = 1-3 (recall) and ΔV/V ≤ 2% (Fig. 2f peak, one plane), gives 2-6%, and less averaged over the layer.

**Literature.** The cited work [C-010, abstract] derives strain potentials for zone-centre optical modes of crystalline β-Ga2O3 under symmetry-preserving strain; numerical values were not read. It does not address a broad band at an amorphous interface.

**Alternatives.** The interface spectrum comes from a 3 nm amorphous Ga-Si-O layer (Figs. 2b, 2d, 2e), whose vibrations differ from bulk Ga2O3.

**Standard practice.** Test alternatives by measurement or simulation (P-5).

**Strongest reading.** The interface region has spectral weight at lower energy than bulk Ga2O3.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2f, 3b; C-010
- **Would settle it:** Simulated spectra of strained crystalline versus amorphous mixed-oxide interface.
- **Summary:** A ~30% shift is far larger than 2% strain would give; composition change is the obvious alternative and is not excluded.

### C-04: observation, Sec. 2.3, p.6

**Claim (verbatim).** "GaOSiC-Si-A exhibited distinct interfacial modes near 28 and 55 meV" (Sec. 2.3, p.6; Fig. 3c,d; Conclusion)

**Internal evidence.** Fig. 3d: interface spectrum has a broad maximum ≈53.5 meV, above both bulk spectra: a real interfacial feature. Its ≈29 meV shoulder sits on the Ga2O3 bulk peak (≈28.5 meV) and is below it in intensity; in Fig. 3c the lower circle encloses a very dark region. The calculated interface PDOS (Fig. 3e) and map (Fig. S7b) mark features near 13 and 55 meV, not 28. The calculated spectral conductance of the Si model does peak near 28 meV (Fig. 3f, arrow), which supports a transport feature there, though not interface localization.

**Literature.** Crystalline Si has vibrational density of states near these energies (recall); not checked against a source.

**Alternatives.** Delocalized (dipole) signal from the neighbouring Ga2O3 in a 35/25 mrad geometry can produce the 28 meV weight.

**Standard practice.** Show unprocessed spectra, background removal, integration windows, replicate lines and off-axis data to suppress delocalized signal (P-6, P-11).

**Strongest reading.** An interface-localized mode near 55 meV in the Si-assisted annealed lamella.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d,e,f; Fig. S7b
- **Would settle it:** Off-axis or spectrum-decomposition analysis showing a 28 meV component that is not bulk leakage.
- **Summary:** A feature near 55 meV is visible; the 28 meV one coincides with the Ga2O3 bulk peak, is faint in the map and is not a marked feature of the simulated interface spectra, though Fig. 3f peaks there.

### C-05: observation, Sec. 2.3, p.6

**Claim (verbatim).** "together with a shift of the adjacent SiC phonon branches toward lower energies near the interface" (Sec. 2.3, p.6; Fig. 3c,d)

**Internal evidence.** Fig. 3c shows SiC bands essentially flat up to the interface to within the reading precision. The SiC spectra of panel d do peak lower than those of panel b (≈37 vs ≈42 meV), but that compares two lamellae, not positions.

**Alternatives.** Energy-scale or zero-loss alignment differences between data sets.

**Standard practice.** Fitted peak energy versus position (P-6).

**Strongest reading.** The SiC bulk spectrum differs between the two data sets.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 3c,d
- **Would settle it:** Fitted SiC peak energies against distance, with uncertainty.
- **Summary:** No position-dependent SiC peak energies are given, and the map shows no clear bend.

### C-06: quantity, Sec. 2.3, p.6

**Claim (verbatim).** "From GaOSiC-A to GaOSiC-Si-A, the interface/β-Ga2O3 overlap increased from 62.6% to 68.6%" (Sec. 2.3, p.6; Fig. 3b,d)

**Internal evidence.** Digitizing Fig. 3b,d (overlap = Σ min of area-normalized curves, 0-130 meV) reproduces the values: 63.2 and 69.6%. Swapping references: A interface with A/Si-A Ga2O3 reference gives 63.2/69.4%; Si-A interface gives 62.9/69.6%. At fixed reference the change is −0.9 to +0.2 points (two digitizations); after shifting one data set 1-4 meV to align it, −7.5 to +0.8. The two 'bulk' Ga2O3 spectra differ (peaks ≈31 vs ≈28.5 meV), though bulk Ga2O3 should be the same material.

**Alternatives.** Reference differences from thickness, orientation, energy alignment or processing.

**Standard practice.** A common reference, or reference reproducibility shown (P-14, P-2).

**Strongest reading.** The quoted numbers follow from the plotted curves but do not show an interface change.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,d
- **Would settle it:** Raw spectra of both lamellae with a common energy calibration and reference.
- **Summary:** Using the same bulk reference for both interfaces removes the increase; it comes from the Ga2O3 reference spectra differing.

### C-07: quantity, Sec. 2.3, p.6

**Check.** Digitized: 70.9 to 74.3%. With either SiC reference held fixed the Si-A interface overlaps more (70.9→76.5 or 69.7→74.3). No uncertainty is given, and the two SiC references overlap each other only 86%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 3b,d
- **Summary:** Reproduced from the figure, and the rise persists with a common SiC reference.

### C-08: quantity, Sec. 2.3, p.6-7

**Claim (verbatim).** "The overlap shared by all three spectra increased from 41.7% to 56.0%." (Sec. 2.3, p.6-7; Conclusion)

**Internal evidence.** Digitized values 41.7 and 56.4% match the text. With the A bulk references for both: 41.7→45.7%. With the Si-A references: 51.3→56.4%. Most of the change is in the bulk curves: their mutual Ga2O3/SiC overlap, which involves no interface, is 47.6% in panel b and 61.1% in panel d. A rigid calibration offset does not explain it: aligning the data sets by 1-4 meV still gives a rise of only about 3-5 points.

**Alternatives.** Differences between lamellae (thickness, delocalization, energy alignment) rather than interface physics.

**Standard practice.** Common references, uncertainties and replicates (P-14, P-2, P-11). EELS intensity is not a density of states and overlap is not a transport coefficient.

**Strongest reading.** With common references the Si-A interface spectrum overlaps the two bulks moderately better (about 4-5 points, mostly through SiC).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,d
- **Would settle it:** Re-analysis with reproducible bulk references and replicate acquisitions.
- **Summary:** With a common bulk reference the rise is about 4-5 points, not 14.

### C-09: model, Sec. 2.3, p.7

**Check.** Fig. 3e shows interface weight at 10-60 meV overlapping both. No matching curve for GaOSiC-A is shown, so this says nothing about improvement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e
- **Summary:** The calculated interface PDOS overlaps both bulks.

### C-10: model, Sec. 2.3, p.7

**Claim (verbatim).** "Spatially resolved phonon spectra calculated from the annealed atomistic models also reproduced localized bridging features in GaOSiC-Si-A that were absent from GaOSiC-A" (Sec. 2.3, p.7; Fig. S7a,b)

**Internal evidence.** Fig. S7b circles features near 13 and 55 meV. Experiment reports 28 and 55; no 13 meV feature is reported (the maps lose signal at low energy).

**Alternatives.** Features of a perfectly crystalline model slab need not match a locally crystallized layer.

**Standard practice.** Compare energies quantitatively (P-9).

**Strongest reading.** The model reproduces a localized mode near 55 meV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S7a,b; Fig. 3d
- **Would settle it:** Calculated EELS-like spectra for the model, compared mode by mode.
- **Summary:** Localized features appear, near 13 and 55 meV, not the measured 28 and 55.

### C-11: model, Sec. 2.3, p.7

**Claim (verbatim).** "Two additional contributions within 20-40 and 40-60 meV appeared in GaOSiC-Si-A but were absent from GaOSiC-A." (Sec. 2.3, p.7; Fig. 3f)

**Internal evidence.** Fig. 3f: at 30 meV A ≈3.7 and Si-A ≈6.4; at 45 meV ≈1.8 and ≈4.4 W m⁻² K⁻¹ meV⁻¹. Band integrals: 20-40 meV, 74 vs 115; 40-60 meV, 27 vs 59 MW m⁻² K⁻¹ (digitized, about ±7%).

**Alternatives.** The wording may mean distinct peaks are absent from A.

**Standard practice.** Text should match figure (P-10).

**Strongest reading.** Si-A has about 1.6 and 2.2 times the calculated conductance of A in these bands, with new peak structure.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f
- **Would settle it:** Rewording; model replicas for the size of the difference.
- **Summary:** The GaOSiC-A curve is clearly nonzero in both bands; the contributions are enhanced, not newly present.

### C-12: model, Sec. 2.3, p.7

**Claim (verbatim).** "Below 20 meV, a transport channel was present in both models but was markedly enhanced in GaOSiC-Si-A." (Sec. 2.3, p.7; Fig. 3f)

**Internal evidence.** Digitized integrals 0-20 meV: Si-A 92, A 95 MW m⁻² K⁻¹. The Si-A peak near 12 meV is about 10% higher (≈7.3 vs ≈6.6), but A is higher below about 7 meV and near 20 meV. The paper's following sentence, that the bridge 'strongly activated the existing low-energy transport channel', rests on this.

**Alternatives.** A reading of peak height alone; that is still not a marked enhancement.

**Standard practice.** Quote band integrals (P-9).

**Strongest reading.** Low-energy conductance is present in both models and about the same; the calculated gain lies at 20-60 meV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3f
- **Would settle it:** Band-integrated values from the raw spectral data, over several structures.
- **Summary:** Integrated over 0-20 meV the two curves are equal within reading error.

### C-13: interpretation, Abstract

**Claim (verbatim).** "Spatially resolved electron energy-loss spectroscopy and molecular dynamics simulations show that this Si layer opens new channels for phonon transport across the interface." (Abstract)

**Internal evidence.** Calculated spectral conductance is higher for the Si model mainly at 20-60 meV (Fig. 3f), but the same energies already carry heat in the A model, and the low-energy part is unchanged (C-12). EELS overlap evidence is weaker than stated (C-06, C-08).

**Alternatives.** The model gain may come from replacing a thick disordered graded mixture by sharp crystalline layers, that is from less disorder, not from added modes.

**Standard practice.** A control model with an amorphous Si or a sharp direct interface (P-4, P-5); more than one structure (P-15).

**Strongest reading.** Simulation indicates a crystalline-Si model transmits more heat at 20-60 meV than a disordered direct-bond model; EELS shows an interfacial mode near 55 meV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, S7
- **Would settle it:** NEMD with Si amorphous, crystalline and absent at matched disorder.
- **Summary:** A model shows more conductance at 20-60 meV; EELS shows a local mode but measures no transport.

### C-14: model, Sec. 2.3, p.7

**Claim (verbatim).** "These combined contributions account for the improved phonon transmission across the locally crystallized Si interlayer." (Sec. 2.3, p.7)

**Internal evidence.** Integrating Fig. 3f over 0-120 meV gives about 280 (Si-A) and 223 (A), ratio 1.25 (digitized, about ±7% each); the 20-60 meV gain (about 70) exceeds the total gain (about 57), and 0-20 meV adds none. Fig. S7 heat currents give 1.16. Measured: 165/86 = 1.92. The axis prints W m⁻² K⁻¹ meV⁻¹; if MW is meant, the calculated values are 1.7 and 2.6 times the measured ones. The paper reports no MD conductance and no comparison.

**Alternatives.** Classical statistics, finite size, the chosen disordered structures, or experimental defects could each explain the gap.

**Standard practice.** Report MD G with uncertainty and compare with TDTR (P-15).

**Strongest reading.** The model reproduces the sign of the change and part of its size.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3f, S7c,d
- **Would settle it:** MD conductances with error bars over several structures and sizes.
- **Summary:** The calculated gain, about 1.25 times against 1.9 measured, comes from 20-60 meV, not from low energies; no MD conductance is reported.

## Group C summary

- Verdicts: 3 Supported, 6 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-08, C-13
- Registry changes made in this phase: none
