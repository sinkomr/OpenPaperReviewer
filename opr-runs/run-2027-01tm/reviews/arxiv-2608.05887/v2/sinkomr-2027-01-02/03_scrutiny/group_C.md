# Phase 3: Group C, Orbital reconstruction (XRD, DMFT)

### C-01: VED changes between 100 and 200 K

**Check.** The anisotropy visibly changes between 100 and 200 K. Isosurface levels (9.15 vs 8.3 e/Å³) and colour scales (7.56–9.45 vs 6.37–9.01) differ between panels, so a common-scale or difference map would help.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a–c
- **Summary:** The maps differ clearly; note that isosurface levels and colour scales differ between temperatures.

### C-02: dxz/dyz falls, dxy rises

**Check.** Fig. 3d: dxz/dyz 22.7→18.7 %, dxy 17.05→20.9 %. Errors (about 0.1 %) are fit covariance only, although Sec. V C names unremoved systematic effects; the 150→200 K jump and partial reversal by 300 K deserve a repeat. The CHOD reference is a preprint [C-016].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Summary:** The plotted fit values do this (22.7→18.7 % and 17.1→20.9 %); only statistical errors are given and no repeat crystal is shown.

### C-03: Too large for thermal excitation

**Claim (verbatim).** "This reconstruction, the origin of the dramatic change in VED (Figs. 3(a)–3(c)), is far too large to arise from thermal excitation, since its onset temperature (~ 100 K) is well below the gap energy of 30 meV (~ 350 K)." (Sec. III B, p. 4)

**Internal evidence.** Check of the stated reason: Eg/k_B = 30 meV/(0.0862 meV/K) = 348 K. The change occurs at 150–200 K, where exp(−Eg/2k_BT) = exp(−348/(2×175)) ≈ 0.37. Thermal excitation is not small there. The magnitude argument is stronger: 4 % of the d population is a few tenths of an electron, while a density of states of order 3 eV⁻¹ times k_BT (0.017 eV) times 0.4 gives only about 0.02 electron (order-of-magnitude).

**Literature.** For FeSi, DMFT finds charge-state occupations insensitive to temperature while incoherence fills the gap [C-005]; correlation-driven gap filling therefore need not move orbital occupations.

**Alternatives.** Systematic error in VED or thermal-motion subtraction; lattice expansion changing hybridization (c-axis expansion is large). Neither is excluded.

**Standard practice.** Compare with an explicit model (P-5).

**Strongest reading.** The fitted change is probably too large for rigid-band excitation; its cause is not identified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III B, Fig. 3d; C-005
- **Would settle it:** A computed occupancy-versus-temperature curve, both DFT with Fermi-Dirac and lattice effects, and DFT+DMFT, against Fig. 3d.
- **Summary:** The size may exceed a rigid-band estimate, but 'onset below the gap temperature' does not show it: exp(−Eg/2kT) is already 0.3–0.4 at 150–200 K, and lattice effects are not considered.

### C-04: DMFT spectral redistribution

**Check.** Fig. 3e shows it; changes are modest and mostly between 100 and 200 K (200–400 K curves are close).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e
- **Summary:** Fig. 3e shows modest temperature-dependent changes over about ±1 eV, mostly between 100 and 200 K.

### C-05: Incoherent weight fills and leaves the gap

**Claim (verbatim).** "This smeared incoherent weight, which fills the gap at high temperatures and disappears from the gap at low temperatures (insets of Fig. 3(d)), also drives the insulator-to-metal crossover observed in FeSb2" (Sec. III B, p. 4)

**Internal evidence.** The insets of Fig. 3d are schematics. The calculation is Fig. 3e: at E = 0 the 100 K spectrum is about 2.4 eV⁻¹, near a local peak; the minimum, about 1.2 eV⁻¹ near −40 meV, is not zero. At E = 0 the weight rises on cooling, from about 2.0 (400 K) to 2.35 eV⁻¹ (100 K): the opposite of filling on heating. At −40 meV it falls on cooling, from about 1.7 to 1.2 eV⁻¹, but no gap is shown at any computed temperature.

**Literature.** The picture of incoherence filling a gap is established for FeSi [C-005].

**Strongest reply.** The dip at −40 meV is the gap, offset from E = 0, and it fills on heating. A partial dip does fill, but the text and Fig. 3 caption speak of a gap around E_F, and nothing at 100 K is gapped.

**Alternatives.** The chemical potential may be misplaced, or the gap may open only below 100 K; the paper shows neither.

**Standard practice.** Spectra at temperatures where the sample is insulating.

**Strongest reading.** The calculated dip near E_F becomes shallower as T rises.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e
- **Would settle it:** DMFT spectra below 100 K showing a gap at the chemical potential, with orbital resolution.
- **Summary:** The cited insets are drawings; the calculated spectrum (Fig. 3e) has about 2.4 eV⁻¹ at E_F at 100 K, so the calculation shows no gap there.

### C-06: Consistent with DMFT

**Claim (verbatim).** "consistent with dynamical mean-field theory calculations." (Abstract; Sec. IV ('reproduced by DFT+DMFT'))

**Internal evidence.** Fig. 3e gives one local spectrum per temperature, without orbital resolution or occupancies. The measured quantity (Fig. 3d) is never computed. The summary's 'reproduced by DFT+DMFT' goes further than the abstract.

**Literature.** DMFT on the related FeSi finds occupations nearly temperature-independent [C-005].

**Alternatives.** Spectral broadening can occur with no net orbital transfer.

**Standard practice.** Plot the calculated occupancies with the data.

**Strongest reading.** DFT+DMFT shows temperature-dependent spectral redistribution, qualitatively compatible with some change in occupation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3e, Sec. III B
- **Would settle it:** DFT+DMFT orbital occupancies at 50–300 K plotted with Fig. 3d.
- **Summary:** DMFT is shown only as total local spectra; no orbital occupancy is computed, so the measured dxz/dyz-to-dxy transfer is not reproduced.

### C-07: XRD visualizes a correlation-driven reconstruction

**Claim (verbatim).** "Synchrotron X-ray diffraction visualizes a correlation-driven reconstruction of the bulk Fe 3d orbital occupation in real space" (Abstract)

**Internal evidence.** Fig. 3a–d show a change between 100 and 200 K (C-01, C-02). 'Correlation-driven' rests on C-03 and C-06, which do not carry it. Measurements are on bulk material; none on the films.

**Literature.** See C-005 for FeSi.

**Alternatives.** Lattice expansion and hybridization change; diffraction systematics the authors name (absorption, extinction, saturation).

**Standard practice.** Replicate and error budget (P-2, P-7).

**Strongest reading.** Synchrotron XRD shows a temperature-dependent redistribution of the fitted Fe valence density between 100 and 200 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-005
- **Would settle it:** Repeat on a second crystal with systematic errors, and a quantitative calculation distinguishing correlation from lattice effects.
- **Summary:** A temperature-dependent change in the fitted valence density is shown; that correlations drive it is not, and XRD was not done on the transport films.

### C-08: Antibonding weight weakens Fe–Fe bonds

**Check.** Petrovic et al. [C-012] find the volume expansion anomaly dominated by the c axis and discuss dxy occupation. Fig. S3 not supplied.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III B
- **Summary:** Petrovic et al. report anomalous c-axis expansion attributed to t2g population change.

### C-09: Polarization strongest at low T

**Claim (verbatim).** "The polarization should therefore be most pronounced at low temperatures, in conjunction with the disappearance of the incoherent weight from the gap." (Sec. III B)

**Internal evidence.** The argument is qualitative; Fig. 2i implies zero Zak phase and Fig. 3e no gap.

**Literature.** None offered.

**Alternatives.** Temperature dependence of surface transport from carrier density and mobility.

**Standard practice.** A calculation of the quantity claimed.

**Strongest reading.** Bond occupation may change surface electronic structure with temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-05, C-05
- **Basis:** paper: Fig. 2i, Fig. 3e
- **Would settle it:** Polarization or surface charge computed from finite-temperature DMFT.
- **Summary:** No polarization is computed at any temperature, and both premises (a nonzero polarization and a low-T gap in the calculation) fail.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-07
- Registry changes made in this phase: none
