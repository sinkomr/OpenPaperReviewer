# Phase 3: Group D, coupling feature and interface states

### D-01: Peak position is independent of photon energy

**Check.** Fig. 6(i) shows the fitted peak at about −0.15 to −0.23 eV at all energies.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6(i)
- **Summary:** The fitted positions scatter narrowly about −0.19 eV.

### D-02: The −0.2 eV maximum is the E2g coupling signature

**Claim (verbatim).** "alongside a distinct feature in the π band signal that coincides with the known E2g electron-phonon coupling (EPC) signature [47, 48]." (Sec. IV C)

**Internal evidence.** I_π has a step at E_F and a deep minimum near the Dirac point (about −0.45 eV), so a maximum between them near −0.2 eV is expected from those two bounds. The mask stripes (0.065 Å⁻¹ total each) also begin to overlap near |E − E_D| ≈ v·0.065/2 ≈ 0.23 eV (v ≈ 7 eV·Å from Fig. 6(b)), shrinking the sampled area from about −0.22 eV downward. The authors report the peak intensity changes with alignment.

**Literature.** Calandra and Mauri describe a kink in the dispersion near −0.195 eV from the E2g mode (and −0.16 eV from A1') [C-006]; that is a feature of the self-energy in momentum-resolved data.

**Alternatives.** Dirac-point minimum from misalignment or gap-like structure; mask overlap; Fermi function. For a momentum-independent self-energy the momentum integral of the spectral function equals 1/v_bare, so a kink does not by itself make a peak (standard result, judgement).

**Standard practice.** Extract dispersion or MDC width versus energy (P-17).

**Strongest reading.** I_π has a maximum near −0.2 eV at all photon energies, which coincides in energy with the known kink; that it is the coupling signature is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(e)-(h), App. A; C-006
- **Would settle it:** MDC fits giving Re Σ and the linewidth, and the same integration applied to a simulated spectrum without coupling.
- **Summary:** The energy coincidence holds, but a maximum between the Fermi cut-off and the Dirac-point dip arises without phonon coupling, so it does not identify the coupling.

### D-03: Optimal photon energy for electron-phonon coupling

**Claim (verbatim).** "Third, we identify the optimal photon energy for resolving electron-phonon coupling in MLG." (Sec. I)

**Internal evidence.** Sec. IV C reports a peak position that does not change with hν and notes intensity depends on alignment. No optimum is stated.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** A figure of merit (kink contrast, linewidth, counts) versus hν.

**Strongest reading.** Nothing is established about an optimal energy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. I, IV C, V
- **Would settle it:** State the photon energy and the figure of merit, or drop the sentence.
- **Summary:** No section, figure or conclusion names such a photon energy or a criterion for it.

### D-04: Number of scans

**Check.** (200 − 20)/2 + 1 = 91. Either ten scans were left out without saying so, or the number or range is wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. II B, IV C
- **Would settle it:** State which scans were used.
- **Summary:** 20 to 200 eV in 2 eV steps is 91 energies, not 81.

### D-05: Four distinct interface states

**Claim (verbatim).** "our scans resolve four distinct electronic states localized at the interface, labeled g1 , l1 , g2 , and l2" (Sec. IV C)

**Internal evidence.** In Fig. 6(e),(f),(h) I_B shows a shoulder near −0.55 eV and one broad maximum near −1.7 to −2.2 eV; l1, g2 and l2 are not separately visible. Four Lorentzians, a Gaussian, a sigmoid near the detector edge and an offset are fitted; the paper says the energies did not change with fit constraints but lists neither the constraints nor the test, and widths and uncertainties are not reported.

**Literature.** Two of the energies are said to match earlier reports of buffer-layer states; Emtsev et al. could not be opened (C-008).

**Alternatives.** Momentum-integrated background also holds incoherent π weight, replica and SiC emission and secondaries; a broad hump can be split in many ways.

**Standard practice.** Show fit residuals, parameter table, fits with three components, and curvature of raw data (P-6).

**Strongest reading.** There is non-dispersing structure near −0.55 eV and a broad feature below −1 eV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6(e)-(h)
- **Would settle it:** A buffer-only sample measured the same way, and a model-comparison of 2, 3 and 4 components.
- **Summary:** The background shows a shoulder and a broad hump; four components come from the fit model, whose constraints are not given.

### D-06: State energies are constant with photon energy

**Check.** Fig. 6(i) shows flat series near −0.56, −1.17, −1.68 and −2.26 eV. Whether the positions are constrained in the fit is not said; that they are states is judged in D-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(i)
- **Summary:** The fitted values are stable, conditional on the unstated fit constraints.

### D-07: States originate from the ZLG

**Claim (verbatim).** "Finally, we resolved four nondispersing electronic states, which originate from the ZLG." (Abstract)

**Internal evidence.** The argument is flatness versus hν, agreement of two energies with earlier work and DFT comparisons.

**Literature.** Cavallucci and Tozzini (opened) give DFT for the buffer layer [C-007]; a DFT peak near one energy is not an identification. Emtsev et al. not opened (C-008).

**Alternatives.** Any localized or momentum-integrated density of states is non-dispersing in k_z, including MLG-derived scattered weight and defect states.

**Standard practice.** A buffer-layer-only control (P-4).

**Strongest reading.** Structure in the background is compatible with buffer-layer states, most directly near the energies reported before.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV C; C-007
- **Would settle it:** Measure the bare buffer layer and compare.
- **Summary:** Lack of photon-energy dispersion does not locate a state in the buffer, and two or more components are not independently resolved.

### D-08: Orbital character

**Check.** No calculated or tabulated cross section is plotted against Fig. 6(j), and final-state effects shown elsewhere in the paper modulate it. [49] and [56] were not opened.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(j)
- **Would settle it:** Overlay tabulated cross sections, or use polarization dependence.
- **Summary:** A fall in intensity with photon energy is shared by many subshells and is not compared quantitatively with any cross section.

### D-09: Si hybridization from a crossover

**Check.** The inset shows l2 and g2 differing by a small amount with no error bars, from a four-component fit (D-05). The tables [56] were not opened.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(j)
- **Would settle it:** Error bars and a second Si-sensitive measurement.
- **Summary:** The crossover of two fitted areas near 130 eV is slight and has no uncertainty.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
