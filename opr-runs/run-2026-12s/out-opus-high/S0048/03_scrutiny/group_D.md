# Group D: Photoluminescence and electron–phonon coupling

Passages re-read: pp. 10–11 (Sec. 3D), pp. 15–16 (Discussion, Conclusion); Fig. 5(b, c, e, f) cropped at 300 dpi; Fig. S11; Experimental section (no PL paragraph). Reference read: [31] (C-003, full text).

### D-01: Vibronic sub-peaks appear on cooling, enhanced below 150 K

**Check.** Fig. 5(b,c,e) and Fig. S11 show a broad band at 300 K and structured sub-peaks on cooling, strongest below ≈ 150 K and sharp below TN. [31] reports the same behaviour in bulk CrPS₄ [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5; Fig. S11; C-003
- **Summary:** Structured PL sub-peaks appear on cooling below ≈ 150 K, as also reported in [31].

### D-02: S extracted as I(0-1)/I(0-0) at each temperature

**Claim (verbatim).** "We calculated S from the relative intensities of the first-order phonon replica and the zero-phonon transition, i.e. 𝑆 = 𝐼0−1 ⁄𝐼0−0 at each temperature" (p. 10)

**Internal evidence.** I(0-1)/I(0-0) = S is the zero-temperature Poisson ratio of the Franck–Condon relation quoted on p. 10. At 120 K the fitted Gaussians are ≈ 30 meV wide, about as wide as their 29 meV spacing, so the split into 0-0 and 0-1 is not unique (Fig. 5c). At 300 K the two Gaussians lie ≈ 86 meV apart (Fig. 5e). They are not a zero-phonon line and its first ≈ 29 meV replica, so the 170–300 K "S" values measure a different quantity. Whether heights or areas are used, how many Gaussians are used at each temperature, and the PL instrumentation are not stated (P-2, P-25; Q-17). [31] shows that a Si detector distorts the line shape below 1.3 eV [C-003], and this window starts at 1.24 eV.

**Literature.** Huang–Rhys analysis suits localised Cr³⁺ centres [C-010], provided the same zero-phonon line and replica are identified throughout.

**Strongest reading.** Below ≈ 150 K, where a vibronic series is resolved, the ratio approximates S; above, the plotted ratio compares two broad bands and is not S.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(c, e, f); p. 10; C-010; C-003
- **Would settle it:** the full decomposition at every temperature in Fig. 5(f), with fit components, areas and detector response correction.
- **Summary:** The ratio is S only where a vibronic series is resolved; above ≈ 150 K it compares two unrelated broad bands.

### D-03: S rises suddenly at ~T*

**Claim (verbatim).** "Interestingly, it also showed a sudden rise at~T*." (p. 10; p. 15; Fig. 5f)

**Internal evidence.** Read from Fig. 5(f): S ≈ 0.72–0.88 at 40–140 K, 0.23 at 170 K, 0.24–0.38 at 200–300 K. The step lies between 140 and 170 K, with no point in between; the "T*" label sits at 140 K. It is 40–70 K above the Raman onset (≈ 90–100 K, B-03) and above the stated T* ≈ 120 K. Across 40–140 K S scatters by ± 0.08 with no feature at 120 K. The temperatures in Fig. 5(f) (40, 60, 80, 100, 140, 230 K among them) are not those of the stacked spectra in Fig. S11, so the underlying fits are not shown.

**Literature.** [31] finds that the vibronic band P disappears above ≈ 150 K as emission switches to the broad 4T2 fluorescence [C-003], which places a change of spectral decomposition in the same 140–170 K interval.

**Alternatives.** The switch in emitting state, together with the switch from a multi-Gaussian to a two-Gaussian fit (D-02), produces a step in the plotted ratio without any change in S.

**Strongest reading.** The plotted ratio steps down between 140 and 170 K on warming, where the vibronic band disappears.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 5(f); Fig. S11; C-003
- **Would settle it:** PL spectra every 5–10 K from 100 to 180 K with a single fit model, showing where S changes.
- **Summary:** The step lies at 140–170 K, not ~120 K, and coincides with the known change of emitting state.

### D-04: Vibronic progression indicates stronger electron–phonon coupling around T*

**Claim (verbatim).** "The setting of vibrionic progression in photoluminescence spectra suggests the strengthening of electron-phonon coupling around T*." (Abstract; p. 10)

**Internal evidence.** The evidence is the appearance of structured sub-peaks (D-01) and the S step (D-03). In the configuration-coordinate model the paper uses (p. 15), S = K(ΔQ)²/2ħω. Taking S from ≈ 0.25 to ≈ 0.8 needs ΔQ to grow by √3.2 ≈ 1.8 (Calculation, Phase 5 M-5). That is a large change in the excited-state displacement, while the Raman frequencies change by 0.1–2% across T* (B-03). The paper measures no bond-length change.

**Literature.** [31], which the paper cites, explains the same spectral change: phosphorescence from 2Eg (the structured band) dominates below ≈ 100 K and gives way above ≈ 150 K to fluorescence from thermally repopulated 4T2g, with a ≈ 10 meV barrier. It also finds that the 0-0 energy of that band moves by only 5 meV between 298 and 4 K, from which it concludes that the transitions are "hardly affected by thermal expansion of lattice and electron-lattice interaction" [C-003]. (That statement concerns the band's thermal shift; [31] also infers a displaced 2Eg minimum from the vibronic progression itself, so it does not deny electron–phonon coupling in the 2E state. The argument here rests on the change of emitting state.) The paper does not test this alternative.

**Alternatives.** (1) A thermally activated change of emitting state [C-003]: not addressed. (2) An artefact of the fitting model change (D-02): not addressed. (3) Thermal broadening that smears resolved replicas at high T: not addressed.

**Standard practice.** Separate the 2E and 4T2 contributions (NIR detection below 1.24 eV, time-resolved PL) before assigning a change to S (P-8, P-25, P-26).

**Strongest reading.** A resolved vibronic progression appears in the PL below ≈ 150 K. The data do not show that electron–phonon coupling strengthens; a documented change of emitting state accounts for the same observation.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Fig. 5; Fig. S11; p. 15; C-003
- **Would settle it:** NIR and time-resolved PL across 80–180 K separating the 2E and 4T2 bands, with S extracted from the 2E band alone.
- **Summary:** The appearance of vibronic structure is the known 4T2→2E emission crossover; no strengthening of coupling is shown.

### D-05: Average vibronic spacing 29 meV

**Claim (verbatim).** "The average vibronic spacing is found to be 29 meV" (p. 15)

**Internal evidence.** Recomputed from Gaussian centres read off Fig. 5 (± 1–2 nm each, so ± 3 meV per spacing; Phase 5 M-5): at 120 K the spacings are 29.1, 29.3, 25.4, 24.4 meV (mean ≈ 27); at 40 K they are 33.4, 34.5, 28.9 meV (mean ≈ 32). "29 meV" matches the first two spacings at 120 K. No uncertainty or temperature dependence is given (P-3).

**Literature.** [31] reports an average spacing of ≈ 32 meV for bulk CrPS₄ [C-003], close to this paper's 40 K value.

**Strongest reading.** The spacing is ≈ 27–34 meV, depending on temperature and replica, and ≈ 29 meV for the first replicas at 120 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b, c); C-003
- **Would settle it:** fitted replica positions with uncertainties at each temperature.
- **Summary:** 29 meV holds only for the first replicas at 120 K; at 40 K the spacing is ≈ 33–35 meV, as in [31].

### D-06: The B4 shear mode mediates the progression

**Claim (verbatim).** "which indicates that the octahedral shear vibrational mode (Raman mode B4) with wavenumber of 234 cm-1 is responsible for the vibronic progression (Figure 2(d))." (p. 15; Conclusion p. 16)

**Internal evidence.** 29 meV = 233.9 cm⁻¹, so the conversion is right. With a ± 3 meV spacing uncertainty and 27–34 meV across temperatures (D-05), the candidate modes include A4 (≈ 26.8 meV), B4 (28.9), B5 (32.0) and A5 (33.5 meV) (Table S1). No intensity or symmetry argument singles out B4. The Conclusion's "confirming … primarily mediates" goes beyond a numerical match.

**Literature.** [31] assigns its ≈ 32 meV progression to a mode at 256.6 cm⁻¹ [C-003].

**Strongest reading.** The progression involves one or more modes in the ≈ 215–270 cm⁻¹ range, which includes B4.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: Fig. 5(b, c); Table S1; C-003
- **Would settle it:** resolved replica spacings with uncertainties at low temperature, compared with all modes in 200–280 cm⁻¹ (or a PLE / resonance Raman test).
- **Summary:** A ≈ 29 ± 3 meV spacing that shifts to ≈ 33 meV at 40 K cannot single out B4 among four nearby modes.

### D-07: PL from 2E → 4A2

**Check.** [31] assigns the structured ≈ 1.3–1.36 eV band to 2Eg → 4A2g phosphorescence [C-003], matching the 1.24–1.41 eV window used here. At high temperature, [31] finds that most emission is the 4T2g band at 1.13 eV, outside this window, and the paper says so.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003
- **Summary:** The 2E → 4A2 assignment of the measured band agrees with the cited study.

### D-08: Absorption studies showed a similar enhancement of S

**Check.** Only the abstract of [30] could be read; it does not mention a Huang–Rhys factor or any change near 120–140 K [C-002].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-002
- **Would settle it:** the full text of [30], at the figure that reports S versus temperature.
- **Summary:** The cited source's full text was not available; its abstract does not mention S.

### D-09: Octahedral modification increases ΔQ, coupling more vibrational states

**Claim (verbatim).** "Around T*, the octahedral modification in CrS6 leads to changes in the effective Cr-S bond length ( ∆𝑟 ) which leads to changes in the configurational coordinate … this leads to coupling of more vibrational states with the electronic state through vibronic progression" (p. 15)

**Internal evidence.** No Δr is measured. The required growth of ΔQ (≈ 1.8×, D-04) is not compared with any structural datum. The CrS₆ distortion is not established (B-07).

**Literature.** [31] finds the 0-0 energy of the band moves by only 5 meV between 298 and 4 K and attributes the line-shape change to the emitting-state crossover [C-003].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04, B-07
- **Basis:** paper: p. 15; Fig. 5(d); C-003
- **Would settle it:** a measured Cr–S bond-length change across T* of the size needed to change S by a factor ≈ 3.
- **Summary:** The ΔQ mechanism is asserted, has no structural measurement behind it, and needs an implausibly large displacement change.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04
- Registry changes made in this phase: none
