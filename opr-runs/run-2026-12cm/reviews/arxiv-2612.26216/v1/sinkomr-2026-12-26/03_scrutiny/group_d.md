# Phase 3: Group D, Excitonic lines and carriers

### D-01: energy shifts

**Claim (verbatim).** "Moreover, excitons in capped MoSe2 undergo energy shifts" (Abstract; Sec. 3.3, Figs. 3a,c,f)

**Internal evidence.** Fig. 3f shows lines near 1608–1623, 1630–1645 and 1658–1672 meV against bare CX 1626.5 and X0 1657.3, measured on the same sample before capping (Sec. 3.3). Spot-to-spot variation of bare values is under 1 meV in E_X−E_CX.

**Literature.** Shifts of this size on encapsulating MoSe2 are reported [C-005].

**Alternatives.** Calibration drift is not discussed, but shifts in both directions cannot come from a single offset.

**Standard practice.** State the spectrometer calibration uncertainty.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3c, 3f
- **Summary:** Lines sit several to more than ten meV from the bare positions measured on this sample before capping.

### D-02: splitting into extra lines

**Claim (verbatim).** "split into up to two additional lines." (Abstract; Sec. 4)

**Internal evidence.** Additional lines are observed. Fig. 4a shows many separate islands about 100 nm across, so a diffraction-limited spot (about 1 µm at NA 0.7, 532 nm excitation) covers many, each with its own cap grains above.

**Literature.** Localized excitons below the trion are reported in MoSe2 heterostructures [C-014].

**Alternatives.** Inhomogeneous ensemble of islands; defect-bound or localized excitons; cap background entering broad fits. None is excluded by power, temperature, polarization or field dependence (P-15).

**Standard practice.** Show that the lines co-occur at single-island scale and respond as one multiplet.

**Strongest reading.** Capped spots show up to two lines beyond the two usual excitonic lines.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3f, 4a
- **Would settle it:** Power and temperature series on one spot, and PL on isolated larger flakes.
- **Summary:** Up to four lines are fitted per spot, but nothing shows they are split states of one exciton and not emission from different islands or localized states in one spot.

### D-03: line count

**Check.** Fig. 3f's legend has a '1 line' class and one circle is plotted near 1633 meV (FWHM 45 meV). The established range is 1 to 4 lines. Would settle it: the number of spectra in each class.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3f and its legend
- **Would settle it:** A table of spots and fitted line counts.
- **Summary:** Fig. 3f also contains a one-line spectrum, so the range is 1 to 4.

### D-04: strongest line is trion

**Claim (verbatim).** "In all observed spectra, the strongest line is identified as the charged exciton" (Sec. 4)

**Internal evidence.** Strong lines cluster near 1634 meV and weaker ones near 1665 meV, about 30 meV apart, matching the bare splitting.

**Literature.** Gate dependence identifies the roughly 30 meV trion in exfoliated MoSe2 [C-008].

**Alternatives.** Localized excitons at similar energy.

**Standard practice.** Gate or power dependence.

**Strongest reading.** The assignment is a reasonable working hypothesis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; C-008
- **Would settle it:** Gate-dependent PL.
- **Summary:** Proximity to the trion energy and a partner about 30 meV higher make the assignment plausible, but no doping, power or field test is made.

### D-05: carriers and Fermi energy

**Claim (verbatim).** "The Fermi energy, defined by equation (3), exhibits only positive values, therefore, its change cannot explain a few meV decrease of EX −ECX in capped MoSe2." (Sec. 4)

**Internal evidence.** ΔE_F can be negative if the cap removes electrons, which the paragraph before proposes. The magnitude argument (E_F ≈ 0.16 meV, recomputed 0.157 meV) would hold, but n = 3.6×10^10 cm^-2 is a fit for one gated exfoliated device [C-008], not this sample. Group means give E_X−E_CX = (1657.3+7.27)−(1626.5+7.7) = 30.4 meV, against 30.1 stated and 30.6 bare, so no few-meV mean decrease exists.

**Literature.** [C-013] reports power-dependent trion binding in MoS2 at room temperature.

**Alternatives.** Unrelated lines from different islands paired as X and CX would give this scatter.

**Standard practice.** Measure carrier density or power dependence.

**Strongest reading.** Line separation varies strongly from spot to spot; its cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4; C-008; C-013
- **Would settle it:** Gate or power dependence on capped spots.
- **Summary:** A positive E_F can still decrease, and the quoted mean change (0.5 meV) is far below the 25.5–35.3 meV scatter.

### D-06: tunnelling through MgSe

**Claim (verbatim).** "The MgSe layer inside the cap has around 10 nm thickness, therefore electrons in the conduction band may still escape to the barrier by tunneling through MgSe." (Sec. 4)

**Internal evidence.** Barrier from Fig. 6b: 3.9 − (4.09 − 0.56) = 0.37 eV. T ≈ exp(−2d·√(2m*ΔE)/ħ) with d = 10 nm and an assumed m* = 0.2–0.3 m0 gives 8×10^-13 to 1.5×10^-15. Even with an attempt rate of 10^14 s^-1 this is ≤10^2 s^-1, against picosecond exciton recombination (≈10^12 s^-1). The rate becomes relevant only below about 2 nm.

**Literature.** Not needed.

**Alternatives.** Pinholes or regions with MgSe much thinner than 2 nm, or defect-assisted transfer, could do it; none is shown.

**Standard practice.** An estimate or a MgSe thickness series.

**Strongest reading.** Escape could occur only where the MgSe is nearly absent.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b
- **Would settle it:** PL against MgSe thickness.
- **Summary:** With the paper's own 0.37 eV barrier, transmission through 10 nm is of order 10^-12 or less, far too small to compete with recombination.

### D-07: in-plane junction lines

**Claim (verbatim).** "Considering the inhomogeneity of the capping material in the vicinity of the MoSe2 flakes, this effect is suspected to cause the formation of additional excitonic lines" (Sec. 4)

**Internal evidence.** The wording is tentative. The conclusions say the AFM 'confirmed' the inhomogeneity, which is of the top surface only (A-04).

**Literature.** Joshi et al. see an extra line at NbSe2–MoSe2 edges and bubbles [C-014], a metal–semiconductor case.

**Alternatives.** As in D-02.

**Standard practice.** Spatially resolved PL correlated with cap structure.

**Strongest reading.** A possible hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4; C-014
- **Would settle it:** Near-field PL on capped islands.
- **Summary:** Offered as a suspicion; the analogue is a different, metal–semiconductor interface and no local measurement is made.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
