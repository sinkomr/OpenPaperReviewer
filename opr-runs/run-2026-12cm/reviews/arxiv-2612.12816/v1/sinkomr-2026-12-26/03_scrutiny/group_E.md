# Scrutiny, group E: Mechanism and DFT

### E-01: Not instantaneous TPA

**Check.** [C-001] gives ZnO two-photon coefficients of about 0.1 to 1.3 cm/GW at 720-770 nm (not 650 nm), or at most about 1.3e-6 cm/kW. Calculation: βI0L ≈ 1.3e-6 × 20 × 0.1 = 2.6e-6, far too small to make the observed dips. This holds whatever the errors in Table 2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 3.6.3; C-001
- **Summary:** At kW/cm2 intensities instantaneous two-photon absorption in ZnO is negligible.

### E-02: ESA, FCA, thermal mechanism

**Claim (verbatim).** "through defect-assisted ESA, free-carrier absorption, and thermally induced carrier dynamics" (Abstract; title)

**Internal evidence.** Only open-aperture CW scans at four intensities exist. Two features do not follow the claimed absorptive process (calculation and reading): dip depths are nearly intensity-independent for ZnO-rGO, A and B, although βI0 is said to rise up to 20-fold; and B's half-width shrinks from about 4.5 mm at 9.21 to 2 mm at 20 kW/cm2 while z0 = 2.57 mm is fixed. For a fixed-parameter two-photon-like absorber the half-width is z0 at small signal and grows at large signal. Excited-state lifetimes, ESA cross-sections and temperature rise are not measured or estimated.

**Authors' reply.** Sec. 3.6.3 argues that β rises with I0 and is far above two-photon values, so the process is cumulative, "with possible thermally induced contributions". The second point holds (E-01). The first rests on Table 2 (D-04, D-06), and a cumulative response can also be thermal lensing or scattering, which are not absorption by excited states or free carriers. Figs. 13b and 16 also disagree for Sample A at 2.63 kW/cm2 (about 0.30 against 1.0; see F-02).

**Literature.** In metal-nanoparticle composites, cumulative heating adds thermo-optical terms to nonlinear refraction and absorption [C-002]; a CW Z-scan study of gold colloids attributes its signal to thermal lensing and finds no open-aperture absorption [C-003].

**Alternatives.** Thermal lens with finite collection, thermally induced scattering, microbubbles, convection, sedimentation. Nothing excludes any of them.

**Standard practice.** P-9 is not met. Checklist: P-3, P-9.

**Strongest reading.** The dips are not from instantaneous TPA (E-01). Their origin is open.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 13; paper: Sec. 3.6.3; C-002
- **Would settle it:** Time-resolved CW Z-scan (chopped beam), pulsed Z-scan, closed-aperture and collection-aperture scans, and solvent/carbon-only controls; then a rate-equation fit.
- **Summary:** No measurement separates excited-state or free-carrier absorption from thermal lensing or scattering.

### E-03: Charge transfer and ESA

**Claim (verbatim).** "arising from efficient interfacial charge transfer and enhanced excited-state absorption" (Abstract)

**Internal evidence.** At 650 nm (1.91 eV) ZnO is not excited across its gap, so a transfer of photogenerated ZnO electrons to rGO, as in Sec. 3.6.2, needs a route that is not shown. No rGO dispersion was scanned.

**Authors' reply.** Sec. 3.6.3 notes that two 1.91 eV photons, or defect states, can reach the ZnO bands. Two-photon excitation is negligible here (E-01), pure ZnO shows nothing, and no defect-assisted excitation is measured.

**Literature.** Not needed.

**Alternatives.** rGO or GO alone absorbs at 650 nm and can heat the dispersion and produce the dip.

**Standard practice.** Component controls (P-3). Checklist: P-9.

**Strongest reading.** Adding GO during synthesis changes a ZnO dispersion with no response into one with a dip.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-02
- **Basis:** paper: Fig. 13a; paper: Sec. 3.6.3
- **Would settle it:** Transient absorption or time-resolved PL showing ZnO-to-rGO transfer, plus an rGO-only Z-scan.
- **Summary:** Neither charge transfer nor excited-state absorption is measured, and no rGO-only scan shows what the carbon does alone.

### E-04: Nd states near EF

**Claim (verbatim).** "the emergence of Nd-induced localized states near the Fermi level" (Abstract; Sec. 3.6.3)

**Internal evidence.** Fig. 14e has no bands from about −1.0 to 0.05 eV relative to EF. Fig. 14f, labelled PDOS of the doped system, shows Nd d near zero from −2 to 0 eV. Fig. 14h shows Nd d at 1-3 states/eV over that same window. These cannot be one calculation. Sec. 2.8 states no spin, 4f or U treatment.

**Authors' reply.** Figs. 14f and 14h both put some Nd d weight just above EF. That narrower statement is not a localized state: the bands just above EF in Fig. 14e are dispersive, the two panels differ several-fold in that weight, and the claimed role (intermediate states for ESA) needs states inside the gap.

**Literature.** A GGA+U study of Nd in ZnO found the gap states to be mainly Nd 4f [C-004].

**Alternatives.** Fig. 14h may be from an isolated or different model.

**Standard practice.** P-11. Checklist: P-11.

**Strongest reading.** Nd substitution in the model moves EF to the conduction-band edge (Fig. 14e).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 14e,f,h; C-004
- **Would settle it:** One consistent spin-polarized calculation with stated Nd content, Nd 4f treatment and U, showing PDOS that matches its band structure.
- **Summary:** Fig. 14h shows Nd d states where the band structure and Fig. 14f show a gap, and no Nd 4f states appear.

### E-05: DFT agreement with gaps

**Claim (verbatim).** "in excellent agreement with the experimentally observed band-gap reduction" (Abstract; Sec. 3.6.3)

**Internal evidence.** DFT: ZnO 1.99 (U = 8 eV), ZnO-rGO 1.21, Nd-doped 1.10 eV. Measured: 3.60 to between 3.06 and 2.57 eV across A-D (0.49 eV among doped samples). The computed rGO value of 0.79 eV is said to be below experiment although no experimental rGO gap is given. The measured values cannot be checked (C-01).

**Literature.** Not needed.

**Alternatives.** Any narrowing mechanism gives the same sign.

**Standard practice.** Stated Nd concentration in the model (P-11). Checklist: P-11.

**Strongest reading.** Computed and reported gaps fall in the same order.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3.6.3; paper: Sec. 3.5
- **Would settle it:** Compare like with like: DFT and measured gaps for the same compositions, with the computed Nd fraction stated.
- **Summary:** Both go down on adding rGO and Nd, but the computed Nd effect is 0.11 eV against several tenths measured, so this is sign agreement only.

### E-06: XPS supports Nd 5d

**Claim (verbatim).** "These orbital contributions are further supported by the experimental XPS results" (Sec. 3.6.3)

**Internal evidence.** Only core levels are shown.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Valence-band spectroscopy. Checklist: P-5.

**Strongest reading.** XPS indicates Nd in Sample C.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8; paper: Sec. 3.3
- **Would settle it:** Valence-band or resonant photoemission.
- **Summary:** Nd 3d core-level spectra say nothing about Nd 5d states near the Fermi level.

### E-07: Structure-nonlinearity link

**Claim (verbatim).** "The strong agreement between experimental observations and DFT results establishes a clear electronic structure and defect-dependent enhancement of nonlinear absorption" (Abstract; Sec. 3.6.3)

**Internal evidence.** No calculation of excited-state absorption or optical transitions at 1.91 eV is made, and no defect model (vacancy, interstitial) is computed. The measured descriptors (microstrain, size) are not plotted against any nonlinear quantity.

**Literature.** Not needed.

**Alternatives.** Composition, dispersion state and heating can produce the sample ordering.

**Standard practice.** A quantitative link. Checklist: P-5, P-9.

**Strongest reading.** The most strained sample (B) is also among the two strongest responders.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-02, E-04
- **Basis:** paper: Fig. 14; paper: Table 1; paper: Table 2
- **Would settle it:** A defect series characterised independently, with intensity- and time-resolved nonlinear measurements and a calculation that predicts an absorption cross-section.
- **Summary:** DFT ground-state densities of states predict no nonlinear absorption, and no measured defect quantity is correlated with β.

### E-08: Why B is best

**Claim (verbatim).** "the exceptionally strong nonlinear absorption response of sample B can be attributed to its favorable defect-state distribution and modified electronic structure" (Sec. 3.6.3)

**Internal evidence.** Sample A, with a similar response, has no comparable extra Raman bands.

**Literature.** Not needed.

**Alternatives.** Dispersion, particle size, GO state.

**Standard practice.** Direct measurement of states. Checklist: P-5.

**Strongest reading.** B has the largest microstrain and extra Raman bands.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Sec. 3.6.3
- **Would settle it:** Measured sub-gap state density for all samples.
- **Summary:** No defect-state distribution is measured or computed for any sample.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-04
- Registry changes made in this phase: none
