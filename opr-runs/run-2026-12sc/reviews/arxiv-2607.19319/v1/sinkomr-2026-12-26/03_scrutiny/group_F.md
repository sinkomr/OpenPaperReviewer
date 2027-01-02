# Group F scrutiny

### F-01: lowest-energy LEE spectrum

**Claim (verbatim).** "To our knowledge, this is the lowest-energy LEE spectrum measured to date, probing the excess at single-phonon energies (below Al's ∼ 41 meV maximum [14]) roughly an order of magnitude below the previous LEE reach [20]." (p.11)

**Internal evidence.** Fig. 3 shows a steep population below 40 meV, from about 0.16 Hz/meV at 13 meV. Its average pulse shape is not shown (A-10); another housing is said to reduce the signal-like rate tenfold (C-06); the rate is bursty (C-02).

**Literature.** [20] reports 375 meV baseline resolution and sub-eV event populations [C-012], well above these energies.

**Alternatives.** The paper defines the LEE by its appearance, a steep rise towards threshold with no established common origin (p.4), and Fig. 3 shows such a rise. That answers the unknown origin but not whether these events are physical and intrinsic to the sensor. Non-Gaussian readout noise, stray light from the housing and pile-up are not excluded. Pure Gaussian noise would fall much faster than the factor ≈12 seen from 13 to 20 meV.

**Standard practice.** Identification of an excess needs dedicated noise and environment controls (P-5).

**Strongest reading.** A near-threshold event spectrum at lower energies than earlier LEE studies, of unestablished origin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.11, Fig. 3; C-012
- **Would settle it:** Noise-trigger controls and spectra under changed shielding and housing.
- **Summary:** a low-energy event spectrum is shown; that it is the LEE is not tested

### F-02: enables future LEE study

**Check.** A forward-looking statement that needs only that near-threshold events can be studied; the data show they can be recorded.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** a low-threshold spectrum is a usable tool for such study

### F-03: axion search projection

**Claim (verbatim).** "as we project, will allow for a terahertz-scale QCD axion search with a magnetic field." (abstract; p.11; Fig. 4 right)

**Internal evidence.** Estimate of this review. At 50 meV, KSVZ g = 2.0e-11 GeV⁻¹ and B = 10 T give χ_eff = gB/m = 7.6e-16. Scaling the corrected Eq. 1 rate (α = 1) to 10 m² and η = 0.22 gives 0.012 signal events/h. Fig. 3 background (≈6e-5 Hz/meV × 20 meV × 4 pixels) is 17/h. In 22 h: 0.27 signal on 380 background. A 3σ excess needs about 1e6 h (≈110 yr); ten times less background, ≈11 yr. The plotted 50% curve (1.2e-11) would need far longer still (≈800 yr).

**Literature.** [47] quotes reach for stated run times of 1 to 1000 days [C-010].

**Alternatives.** A much longer exposure, a lower assumed background or a different background window would change this; none is stated.

**Standard practice.** A projection states exposure, efficiency and background (P-6).

**Strongest reading.** A dish in a magnetic field with such sensors can in principle search for THz axions, an established technique (C-009, C-010); the reach plotted, including coverage of QCD models, is not supported by the stated assumptions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4 right, p.11; C-010
- **Would settle it:** The exposure, area, efficiency and background used, and the script for Fig. 4 right.
- **Summary:** no exposure is stated, and a 22 h run would be short of 3σ by a factor of several hundred in signal significance

### F-04: approaching the fundamental Al limit

**Claim (verbatim).** "this measurement accesses energies that are well below prior LEE characterizations [20], and is approaching the fundamental limit of pure-Al superconducting sensors" (p.4–5; Sec. S1)

**Internal evidence.** Fig. S1 shows the phonon DOS and coupling falling at low energy.

**Literature.** Rests on [14], not opened.

**Alternatives.** Pair breaking is possible down to 2Δ ≈ 0.4 meV, 30 times below 13 meV, as the paper says.

**Standard practice.** 'Approaching' needs the limit quantified (P-5).

**Strongest reading.** Efficient quasiparticle production is expected to get harder below about 10 meV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. S1, Fig. S1
- **Would settle it:** A computed pair-breaking efficiency against energy for this film.
- **Summary:** coupling weakens below about 10 meV, but no sharp limit is shown

### F-05: tens of meV deposits

**Claim (verbatim).** "should such DM interact with Standard Model (SM) particles, it would deposit typically tens of meV of energy under Standard Halo Model assumptions [6]." (p.2)

**Internal evidence.** The range is 1e-3 to 1e5 eV. Elastic kinetic energy is about m × 3e-6 at most: 0.3 µeV at 0.1 eV, 30 meV (maximum about 340 meV) at 10–100 keV. Absorption deposits mc², 1 meV to 100 keV.

**Literature.** [6] gives the halo model; it was not opened and the arithmetic does not need it.

**Alternatives.** None.

**Standard practice.** Recompute (P-6).

**Strongest reading.** meV-scale deposits arise for scattering near the upper end and absorption near tens of meV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.2
- **Would settle it:** Reword with the mass ranges.
- **Summary:** holds for scattering near 100 keV and absorption near 10–100 meV, not across the stated range

## Group F summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
