# Group E: Spectral jitter and the nanoparticle-size series

### E-01: Spectral jumps and intensity fluctuations at 12 K

**Check.** Fig. 4a (300 dpi crop) shows one line that moves between about 659 and 661.3 nm over eight 3 s spectra (≈24 s), with strong changes of intensity, including a weak interval near 15–19 s. The statement is plain from the figure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4a shows a wandering, blinking line.

### E-02: Jitter amplitude of the order of 5 meV

**Check.** The line positions in Fig. 4a span 659.0–661.3 nm (reading ±0.3 nm), i.e. 1.5–2.3 nm. At 660 nm, 1 nm is 2.84 meV by my conversion (E = 1239.84/λ), so the span is 4.3–6.5 meV (1.5 nm = 4.3 meV, 2.3 nm = 6.5 meV). "Of the order of 5 meV" holds for this one emitter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the plotted excursion is 4–6.5 meV for the one emitter in Fig. 4a.

### E-03: A 3 s spectrum with a 1.5 meV line

**Check.** The blue spectrum of Fig. 4b has a line at 661 nm with FWHM ≈0.5 nm, which is 1.4 meV (±0.2); the printed "~1.5 meV" agrees. The line has a shoulder on the red side. The grey spectrum from the same trace is broader (≈1.5 nm, ≈3.5 meV).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the plotted FWHM of the narrowest 3 s spectrum is ≈1.4 meV.

### E-04: Stark effect is "the main cause" of jitter

**Claim (verbatim).** "Stark effect, due to charge fluctuations near the emitter, is known to be the main cause of spectral and intensity jittering." (p. 5)

**Internal evidence.** Stated with two citations; no measurement in the paper tests it (no excitation-power dependence, no applied field, no comparison of jitter with distance). The paper itself later offers other causes for guest/host systems (fluctuating two-level systems from defects, p. 5; poor crystallinity, p. 6).

**Literature.** [15] (C-015, Stark effect on single molecules in a polymer matrix) and [16] (C-016, a review of a semiconductor quantum dot) were not opened. Their titles fit charge-induced Stark shifts as one cause; whether either states "the main cause" for molecules is unknown to me. Reference [1] (C-001, opened) writes that guest transition frequencies "are also influenced by local charges and strain in their environment", so local charges are named there as one factor among others.

**Alternatives.** Two-level-system dynamics in the host, phonon and conformational dynamics of the dendrimer, laser-induced heating at 13 kW·cm⁻², vibration.

**Standard practice.** An attribution of jitter to charge noise is tested by power or field dependence (P-7, P-27).

**Strongest reading.** Charge-induced Stark shifts are a well-known cause of spectral diffusion in solid-state emitters; that it is the main cause here, or in general, is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 5; C-001 (opened, "local charges and strain" are one factor)
- **Would settle it:** the jitter against excitation power and an applied or gated electric field.
- **Summary:** an unquantified, generally phrased claim with sources that were not opened.

### E-05: Few-meV jumps in nanotubes on SiO2

**Claim (verbatim).** "few meV spectral jumps has been reported for the luminescence of carbon nanotubes at 4.2 K due to electrostatic fluctuations on the SiO2 substrate." (p. 5)

**Internal evidence.** Cited to [17] only.

**Literature.** The abstract of [17] (C-017, Noé et al., Nano Lett. 2018) reports cryogenic PL of individual nanotubes on silicon oxide and hBN, used to study electrostatic fluctuations, and "a one order of magnitude reduction in the photoluminescence spectral wandering" on hBN. That fits electrostatic fluctuations on SiO2 as the cause of spectral wandering. The abstract gives no meV figure and no temperature, so "few meV" and "4.2 K" are not confirmed by what I read.

**Alternatives.** Not applicable.

**Standard practice.** A magnitude taken from a source is checked in its text.

**Strongest reading.** Electrostatic fluctuations at SiO2 cause spectral wandering in cryogenic nanotube PL (abstract); the magnitude is unverified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-017 (abstract)
- **Would settle it:** the full text of [17].
- **Summary:** the cause is confirmed by the abstract; the quoted size and temperature are not.

### E-06: NV centres near the surface jump by tens of GHz

**Claim (verbatim).** "NV centers located tens of nanometers from the surface show spectral jumps of tens of GHz (tens to hundreds of µeV) due to surface charge fluctuations." (p. 5)

**Internal evidence.** Cited to [18]. Conversion: 10 GHz = 41 µeV and 30 GHz = 124 µeV, so "tens of GHz" is "tens to hundreds of µeV" as written.

**Literature.** [18] (C-018, Fu et al., arXiv:1001.5449, opened in full). Sample S1 is implanted at 10 keV with depth 14 ± 5 nm (Table I). Its Fig. 3 discussion: "the new track may be tens of GHz away from the previous one", with "the presence of charge traps close to the NV" and "large spectral diffusion observed in these near-surface NV centers". The jumps follow repump-laser charge-state switching, rather than a continuous process, but they are attributed to charge traps near the surface.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-018
- **Summary:** [18] reports tens-of-GHz jumps for NV centres 14 ± 5 nm deep and attributes them to nearby charge traps.

### E-07: Broadening depends on host-crystal thickness

**Claim (verbatim).** "it has been shown in other guest/host systems that the inhomogeneous broadening due to spectral jumps depends on the thickness of the host crystal." (p. 5)

**Internal evidence.** Cited to [19].

**Literature.** [19] (C-019, Gmeiner et al., PCCP 2016): the record carries the title "Spectroscopy and microscopy of single molecules in nanoscopic channels: spectral behavior vs. confinement depth" and a one-sentence abstract ("high-resolution spectroscopy and microscopy measurements on single molecules under one-dimensional confinement"). The title fits the statement but I could not read the paper and so cannot tell what the dependence is or what host and guest were used.

**Alternatives / Standard practice.** Not applicable.

**Strongest reading.** Not settled by what was read.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-019 (title and one-sentence abstract only)
- **Would settle it:** the full text of [19].
- **Summary:** the source's title fits, its content could not be read.

### E-08: Poor crystallinity might explain the jitter

**Claim (verbatim).** "Likewise, poor crystallinity in these small nanoparticles might also explain the large spectral fluctuations." (p. 6)

**Internal evidence.** No crystallinity data. The authors say "structural investigations using transmission electron microscopy are planned to elucidate the crystallinity of the nanoparticles" (p. 6). The SI calls the particles "crystals" (pp. 12–13) with no diffraction or TEM. The claim is phrased as a possibility.

**Literature.** [19] (C-019) is invoked in the same paragraph for defect-induced two-level systems; not read.

**Alternatives.** Surface charges, host dynamics, laser heating, substrate charge traps (SiO2).

**Standard practice.** Electron diffraction or TEM on the particles measured (P-7, P-27).

**Strongest reading.** A possibility, untested here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6 (TEM "planned")
- **Would settle it:** electron diffraction or TEM of particles from each preparation, with the 12 K jitter of emitters in the same particles.
- **Summary:** no structural data; the authors present it as a possibility.

### E-09: The jitter reflects surface proximity, "consistent with" the lifetime reading

**Claim (verbatim).** "the GQD to the nanoparticle surface, consistent with our interpretation of the increase in fluorescence lifetime discussed in the first part of this paper." (pp. 5–6; the sentence begins "the jitter may be due to the proximity of")

**Internal evidence.** The surface-proximity reading of the lifetimes (C-09) is itself unsupported, so agreement with it is not independent evidence; both readings use the same unmeasured quantity, the distance of the GQD from the surface. No distance, particle size, or surface-proximity measurement is available for the emitters of Fig. 4.

**Literature.** None opened for the mechanism.

**Alternatives.** As in E-04 and E-08.

**Standard practice.** Independent tests for a shared mechanism (P-7, P-27).

**Strongest reading.** A possibility ("may be due"), supported only by a reading of the lifetimes that is itself unsupported.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** C-09
- **Basis:** paper: pp. 5–6
- **Would settle it:** jitter against SEM-measured size and against lifetime for the same emitters.
- **Summary:** it adds no evidence of its own: the lifetime reading it leans on is itself unsupported.

### E-10: The emission in Fig. 4c is more stable

**Check.** In Fig. 4c (300 dpi crop) the main line sits at 659.7 nm for the full ≈170 s with no visible wandering at the pixel scale and steady intensity; Fig. 4a shows excursions of several meV and intensity drops within 24 s. The statement is correct for these two emitters. The statement is about one emitter from each preparation (E-12). Fig. 4c also shows weaker lines at ≈655.7 nm (4 nm to the blue of the main line, ≈11 meV), ≈664 and ≈669 nm; the blue one cannot be a phonon replica, and no g(2) is given for this emitter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the larger-NP emitter in Fig. 4c is visibly steadier than the one in Fig. 4a.

### E-11: A 0.7 meV line equals the instrument resolution

**Claim (verbatim).** "decreases to ∼0.7 meV, which corresponds to the current spectral resolution of our setup." (p. 6)

**Internal evidence.** Fig. 4d shows a line of FWHM ≈0.3 nm (±0.05 nm; re-read at 300 dpi in Phase 7), which is 0.85 meV at 660 nm (0.7–1.0 meV over the reading range; the printed value is ~0.7 meV), with a tail on the red side. The resolution is asserted: no spectrometer, grating, slit, pixel size, laser-line or lamp-line measurement is given, and the wavelength per pixel is not stated. A measured width equal to the resolution gives an upper bound on the true width, which could be much smaller. For scale: the radiative limit for τ = 3 ns is ħ/τ ≈ 0.22 µeV (53 MHz), so 0.7 meV is about 3200 times wider (0.85 meV, 3900 times); the paper states this as the goal, not as a result.

**Literature.** [1] (C-001) quotes Fourier-limited ZPLs of 30 MHz for DBT in naphthalene.

**Alternatives.** The width may also include spectral diffusion within 1 s.

**Standard practice.** The resolution is measured with a narrow line (P-5, P-26).

**Strongest reading.** One emitter from the larger-NP preparation shows a line ≈0.7 meV wide at 1 s, as wide as the quoted resolution; the true width is at most that.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** E-10
- **Basis:** paper: Fig. 4d; p. 6
- **Would settle it:** the instrument line shape from a laser or calibration line at 660 nm, and the width of the same spectrum binned over 3 s.
- **Summary:** the plotted width is ≈0.3 nm (0.7–1 meV), near the printed 0.7 meV; the equality to the resolution is asserted.

### E-12: Increasing nanoparticle size reduces jitter and gives near-resolution linewidths (headline)

**Claim (verbatim).** "Finally, we show that increasing nanoparticle size reduces spectral jitter and yields linewidths close to the spectral resolution of our experimental setup (hundreds of µeV)." (Abstract; conclusion)

**Internal evidence.** The evidence is two emitters at 12 K, one per preparation: Fig. 4a, b (standard particles, 3 s per spectrum, 24 s) and Fig. 4c, d (larger particles, 1 s per spectrum, 170 s). The text calls them "encouraging preliminary results" and says "statistical measurements are now needed to link nanoparticle size to GQD emission stability" (p. 6). Missing for the abstract's causal statement: (i) any emitter count; (ii) the size of the particles that hosted these two emitters (SEM of the measured particles is not shown; the S8 histograms of 24 and 25 particles overlap between ≈600 and ≈800 nm); (iii) the same integration time (3 s against 1 s, so the widths of 1.5 and 0.7 meV are not comparable); (iv) separation of size from other changes (the C78 concentration was doubled, and the SI gives it as 1 → 2 and as 0.1 → 0.2 mg/mL; the GQD:C78 ratio is not given); (v) a PS reference measured the same way; (vi) a g(2) for the Fig. 4c emitter. The 0.7 meV width is bounded by the stated resolution (E-11). The hundreds-of-µeV wording is the 700 µeV of one spectrum.

**Literature.** The expectation comes from [19] (C-019), not read, for a different host.

**Alternatives.** Emitter-to-emitter variation of the local charge environment (SiO2 traps, neighbouring particles), different laser-induced effects, preparation-to-preparation differences other than size.

**Standard practice.** A causal size effect needs a series with measured sizes and a statistic per condition (P-11, P-19, P-26, P-27).

**Strongest reading.** One emitter from the larger-NP preparation was steady over ≈170 s with a line ≈0.7 meV wide at 1 s, where one emitter from the standard preparation wandered by ≈5 meV within 24 s. That a larger size causes this, or that it is typical, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** E-10, E-11
- **Basis:** paper: p. 6 ("preliminary", "statistical measurements are now needed"); Fig. 4; Fig. S8; pp. 12–13
- **Would settle it:** the jitter and linewidth at equal integration time for at least 20 emitters per preparation, each tied to an SEM size, plus a PS benchmark.
- **Summary:** two emitters, one per preparation, with unequal integration times and unmeasured particle sizes.

### E-13: Deeper embedding and better crystallinity "will" narrow the line (headline)

**Claim (verbatim).** "Improving the synthesis by embedding the GQDs deeper away from the nanoparticle surface and increasing their crystallinity will lead to a significant reduction in the linewidth by decreasing spectral jittering, as suggested by our preliminary results." (Conclusion)

**Internal evidence.** A forward-looking statement. Its two premises, that the jitter comes from surface proximity (E-09) and from poor crystallinity (E-08), are untested; the "preliminary results" are E-12. The paper gives no depth control, no measure of embedding depth, no crystallinity data, and no estimate of the size of the reduction. The gap to the stated goal is large: from ≈0.7 meV to the ≈0.2 µeV radiative limit, about 3 orders of magnitude (E-11).

**Literature.** [1] (C-001, opened) says that with "very rigid matrices and well-behaved PAH emitters, negligibly small spectral diffusion can be achieved", for example DBT diluted in melted, polycrystalline naphthalene. That supports rigidity as the lever; it does not show that depth or crystallinity of a dendrimer particle is.

**Alternatives.** Other sources of fluctuation, such as the substrate, remain whatever the NP quality.

**Standard practice.** A design rule is stated as a hypothesis unless the variable has been scanned (P-13, P-27).

**Strongest reading.** The narrower form that stands: from one pair of emitters the authors suggest that deeper and more crystalline embedding may reduce the linewidth. The word "will", and a "significant reduction", are not supported.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-08, E-09, E-12
- **Depends on:** E-08, E-09, E-12
- **Basis:** paper: p. 6; Conclusion
- **Would settle it:** a controlled series in embedding depth and crystallinity (TEM-characterized) with linewidth statistics.
- **Summary:** a prediction resting on two untested mechanisms and one pair of emitters.

## Group E summary

- Verdicts: 5 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-10, E-11, E-12 (for E-13)
- Registry changes made in this phase: none
