# Group C: Conduction band and the Fermi edge at M

### C-01: Even-layer CB is broad and has signal above E_F

**Claim (verbatim).** "for the even-layers, there is significant broadening of spectra weight and extra signal intensity above the Fermi level." (Results, p. 5)

**Internal evidence.** Fig. 2k and 2m (2L, 4L, 10 K) show a CB map with no sharp Fermi edge and EDCs that decline slowly from a broad maximum near -0.05 eV and are still at roughly 10-20 % of the maximum at the +0.14 eV edge of the window; Fig. 2j and 2l (1L, 3L) show a sharp edge. Fig. 3c, 3e show the same for 2L from 10 K to 200 K and a compact CB at 250-300 K. Figs. S4f (6L) and S5e (4L, temperature series) add two more films. The observation is shown in several films. Two points weaken it: (i) the 2L panel of Fig. S3a (labelled "2L TiSe2, EDC at CB") shows a sharp edge about 40 meV wide, well fitted by a Lorentzian times a Fermi function, like the 3L panel and unlike Fig. 2k (Q-3 in Phase 0; whether this is a mislabel or a second momentum/film is not stated); (ii) no intensity scale is given for any map, and the colour scales appear saturated.

**Literature.** Not needed for the observation.

**Alternatives.** Instrument and reference: the Fermi level of the analyser reference differing from the film's (see C-05); an inhomogeneous sample (parts of the beam spot at different local potentials); background from He satellite lines. These bear on what the signal means (C-05).

**Standard practice.** A Fermi-edge anomaly should be shown with the resolution, reference edge and a repeat film (P-25, P-20); not given.

**Strongest reading.** In 2L, 4L (and 6L) at 10 K, the ARPES intensity at the CB crossing falls off over about 0.1 to 0.15 eV, against about 0.04 eV in 1L and 3L, with intensity visible at positive energy; this reverses on warming above about 250 K for 2L.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2j-m, Fig. 3c, e
- **Summary:** the even-layer CB edge is broad with intensity above E_F in the figures; S3a is in tension.

### C-02: ~40 meV odd-layer width equals the instrumental resolution

**Claim (verbatim).** "For the odd-layers, the broadening width is as narrow as ~40 meV, generally agree with the total resolution ability of ARPES system." (Results, p. 5)

**Internal evidence.** The printed widths are about 42 meV (1L) and 36 meV (3L). The energy resolution is not stated anywhere in the paper and no reference Fermi edge (gold, polycrystalline metal) is shown. A Fermi edge at 10 K has an intrinsic 10-90 % width of 4.394 k_B T = 3.8 meV (calculation); a resolution Gaussian of width R adds in quadrature, so a width of 36 meV would imply a resolution near 36 meV. Fig. 3g shows the 3L W at 10 K at 36 meV, 32 meV above the Fermi-function value. For a peaked EDC cut off by the Fermi function, the 10-90 % width measured from the peak is dominated by the quasiparticle linewidth and band dispersion rather than resolution. The cited bulk study [25] reports "an overall energy resolution better than 10 meV" with the same He Iα line (C-003); a DA30 analyser with a He lamp normally is of the same order. Either the system is at about 36 meV (which is poor for the paper's use) or the width is intrinsic.

**Literature.** C-003 (resolution better than 10 meV with He Iα). C-001: spectra near E_F should be divided by f convoluted with the resolution.

**Alternatives.** Resolution 36 meV; intrinsic linewidth; sample inhomogeneity.

**Standard practice.** State the resolution and show a reference edge (P-5, P-25, P-26).

**Strongest reading.** The odd-layer edge is about 40 meV wide at 10 K; what limits it is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; Fig. 3g; p. 11 (no resolution given); C-003
- **Would settle it:** the Fermi edge of a clean metal (for example gold) on the same analyser and the same day, with the fitted resolution.
- **Summary:** the energy resolution is not stated or measured, so "agrees with the total resolution" is not shown.

### C-03: Even-layer widths of about 140 meV

**Claim (verbatim).** "for the even-layers, the widths significantly broaden to ~140 meV, and extend far above the Fermi level [Figs. 2(k) & 2(m)]" (Results, p. 5)

**Internal evidence.** The printed widths are about 135 meV (2L) and 147 meV (4L) (Fig. 2k, m); Fig. 3g gives 141 meV for 2L at 10 K (±3 meV); the average "~140 meV" matches within the reading scatter. W is defined as E10% - E90% where the percentages refer to the maximum of the EDC. For the sharp odd-layer EDCs both points lie on the falling edge near the peak; for the 2L and 4L EDCs there is no leading peak and the "10 %" point is placed at about +0.11 to +0.12 eV, where the curve has not reached a flat baseline within the window and no zero level is marked. The number therefore depends on the unmarked baseline and is not on the same footing as the odd-layer value. The qualitative statement (several times wider than the odd layers) is robust because the shape difference is large.

**Literature.** Not needed.

**Alternatives.** A different baseline choice changes W by tens of meV for the monotonic EDCs.

**Standard practice.** A width without uncertainty and with an undefined baseline should be fitted with a model (P-3, P-26).

**Strongest reading.** The even-layer edges are about three to four times as wide as the odd-layer edges at 10 K by this definition, with an uncertainty of order ±20 meV set by the baseline.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2k, m; Fig. 3g (±3 meV reading)
- **Would settle it:** a fit of f(E, T) convoluted with the measured resolution times a model band to all films, with fitted widths and uncertainties.
- **Summary:** the even-layer width of about 140 meV agrees across figures, but its baseline and definition differ from the odd-layer case.

### C-04: Fermi-function fits confirm the E_F calibration

**Claim (verbatim).** "The green curves of the Fermi function confirm the correct calibration of Fermi energy" (SI part C, p. 3)

**Internal evidence.** Fig. S3 fits Eq. (S3), a Lorentzian times a Fermi function with no resolution convolution, to an EDC labelled 2L (a) and one labelled 3L (b); both fits track the data. The fit shows the edge position is consistent with a Fermi function at E_F = 0 for these two curves. It does not show that the E_F reference is the same for the other EDCs (the broad 2L and 4L curves of Fig. 2k, m, which have no Fermi-function edge), and it does not show the calibration reference, date or resolution. The SI text says the 1L and 3L edges are sharp and that this is the check, while the caption labels the first panel 2L; that panel shows a sharp edge unlike Fig. 2k (Q-3). If panel (a) is really a 2L EDC it contradicts the 135 meV edge of Fig. 2k for the same film or shows that the edge depends strongly on momentum; if it is mislabelled, no calibration check is shown for the 2L film.

**Literature.** C-001 (the E_F reference and resolution).

**Alternatives.** An offset of the E_F of the even-layer films (sample potential, local doping, charging) that the 3L fit does not test.

**Standard practice.** An E_F reference from a metal in electrical contact with the film, measured at the same temperature and session, is standard (P-5, P-25).

**Strongest reading.** For the EDC in Fig. S3b (3L) the edge is consistent with E_F = 0; for the 2L panel the label is in conflict with Fig. 2k.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Fig. S3a, b; Fig. 2k (P-19)
- **Would settle it:** the Fermi edge of a metal reference in each session, plus the 2L EDC of Fig. S3a located in the 2L data set.
- **Summary:** S3 checks E_F on a sharp-edge EDC; the 2L label conflicts with Fig. 2k.

### C-05: Extra electrons above E_F transferred from the VB

**Claim (verbatim).** "implying the existence of extra electrons above Fermi level at CB that are transferred from the VB notch, and the strong correlation effect of the CB electrons." (Results, p. 5)

**Internal evidence.** The observation is intensity at positive energy in the EDCs at 10 K (Fig. 2k, m; up to about +0.14 eV, with E10% near +0.1 eV, Fig. 3g). At 10 K, k_B T = 0.86 meV, and the Fermi function at +0.1 eV is exp(-116) (calculation), so there is no thermal occupation to be photoemitted at that energy; at 300 K it is 0.02. In equilibrium photoemission the intensity is the spectral function times the Fermi function (C-001: f(ω) "accounts for the fact that direct photoemission probes only the occupied electronic states"; C-002: "the contributions to the photoemission intensity are the spectral function, the matrix elements and the Fermi-Dirac distribution"; C-003 includes the cutoff in its fits). Electrons "above the Fermi level" are, by definition, in unoccupied states and cannot be photoemitted. The paper does not say how the experiment sees them, whether the excess intensity is a non-equilibrium population, a shift of E_F relative to the analyser reference, a broadened resolution function, sample inhomogeneity in potential, or a background; nor does it show that the broad intensity is k-dependent in the way the CB is. In Fig. 2k, 2m the weak intensity above E_F extends across the whole momentum window shown (0.5 to 1.5 Å^-1), well away from the CB, which is not the dispersion-following pattern of a band. The theory panel of Fig. 4f shows the spectral function A(k, ω) without the Fermi factor, so it cannot be compared with the photoemission intensity above E_F. A value of E10% = +0.106 eV at 10 K (Fig. 3g) lies far beyond the thermal limit of about +2 meV (2.197 k_B T), which is a result "beyond an established limit" in the sense of P-15 that the paper does not discuss.

**Literature.** C-001, C-002, C-003: the Fermi-Dirac factor is part of the photoemission intensity; none reports extra intensity above E_F at low temperature. Monney (C-003) finds a chemical-potential shift of the bands relative to E_F, not occupied states above it.

**Alternatives.** (i) A Fermi-level mismatch or inhomogeneity: part of the film at a different potential gives intensity "above" a reference E_F. (ii) A resolution much worse than assumed for these films (the same analyser measures 36-42 meV edges for the odd layers). (iii) Photoemission from non-equilibrium electrons, which the He lamp does not produce. (iv) An extra background. None is tested in the paper.

**Standard practice.** A Fermi-edge anomaly at 10 K needs a reference edge from a metal, the resolution, repeat samples and a divided-by-f analysis (P-24, P-25, P-26). Not given.

**Strongest reading.** The even-layer EDCs fall off more slowly than a Fermi-Dirac edge of 36-42 meV; the cause is not shown. The claim that this is intensity of electrons in unoccupied CB states transferred from the VB is not established, and in equilibrium photoemission is not possible for states above E_F.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2k, m; Fig. 3g (E10% about +0.106 eV at 10 K); p. 5; C-001; C-002; C-003
- **Would settle it:** a Fermi-edge reference on the same sample holder at 10 K, the same EDCs divided by f(E, T) convoluted with the measured resolution, and the same measurement on an independently grown 2L film; pump-probe ARPES would be needed to see electrons above E_F.
- **Summary:** photoemission cannot show electrons above E_F at 10 K; the extra signal needs another explanation and the paper offers none.

### C-06: A composite boson deviates the Fermi distribution

**Claim (verbatim).** "The electron-hole pairing exciton is a composite boson, thus will result in the deviation of Fermi distribution and the broadening of Fermi edge as shown in Figs. 2(k) & 2(m)." (Results, p. 6)

**Internal evidence.** The sentence is asserted, with no derivation, in the main text or SI. The photoemission cutoff is the Fermi function of the electrons removed from the sample; the existence of a bosonic bound state does not change the distribution of the electron that is removed (it changes the spectral function, which is broad in the paper's model because of a damping chosen by hand, SI G4). A broadened edge from interactions would appear as a change in A(k, ω) around E_F multiplied by f, not as a "deviation of Fermi distribution". In the model (Fig. 4f) the broadening is produced by Γ = η_c = 0.2 eV, which are inputs, and the panel has no Fermi factor. Nothing in the paper shows how a condensate would give intensity at +0.1 eV.

**Literature.** C-001, C-002 as in C-05.

**Alternatives.** As C-05.

**Standard practice.** An explanation of a Fermi-edge change by a boson condensate needs a calculation of the photoemission spectrum including f(ω) (P-24, P-32).

**Strongest reading.** Interactions with excitons or fluctuations can broaden the CB spectral function below E_F; a Fermi-distribution change is not derived.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: p. 6; SI G4; Fig. 4f; C-001
- **Would settle it:** a calculation of I(k, ω) = A(k, ω) f(ω) convoluted with the measured resolution for the model, compared with the EDC of Fig. 2k.
- **Summary:** no derivation links a composite boson to a changed Fermi edge; the theory panel has no Fermi factor.

### C-07: "Chemical potential lift" predicted by the BCS-like theory

**Claim (verbatim).** "the extra intensity above the Fermi level can also be considered as the chemical potential lift of the CB, which is previously predicted by the BCS-like exciton theory" (Results, p. 6)

**Internal evidence.** Only the two citations [22], [25] support it. In [22] (C-002) electron-density conservation in the CDW phase requires a shift of the chemical potential by about +60 meV relative to the bands, "measurable in photoemission". [25] (C-003) measures a temperature-dependent chemical-potential shift of the bands relative to E_F in bulk crystals, with the Fermi-Dirac cutoff included in the fits; neither reports intensity above E_F. A shift of the chemical potential moves the CB relative to the fixed edge; the intensity above E_F stays cut off by f. In Fig. 2n the paper draws a "lift" of the CB above E_F, which is not what [22] predicts (a raised chemical potential fills the CB further).

**Literature.** C-002 and C-003: supports a chemical-potential shift in bulk, not the claim as applied.

**Alternatives.** As C-05.

**Standard practice.** A citation must apply within the conditions of the cited work (bulk, rigid shift).

**Strongest reading.** The exciton-condensate theory of [22] has a chemical-potential shift of tens of meV in bulk; this does not predict photoemission intensity above E_F.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-003; paper: p. 6, Fig. 2n
- **Would settle it:** the page in [22] or [25] that predicts occupied intensity above E_F, if it exists.
- **Summary:** the sources predict a rigid chemical-potential shift, not intensity above E_F.

### C-08: 5L and 6L show the same switch

**Claim (verbatim).** "More APRES data on the thicker TiSe2 (5L and 6L) also exhibit such odd-to-even-layer switch" (Results, pp. 5-6)

**Internal evidence.** Fig. S4 gives CB widths of about 88 meV (5L) and 123 meV (6L), against 36 meV (3L) and 135 to 147 meV (2L, 4L). The 5L film has a "weak notch opening" in the VB that SI part D attributes to "the existence of the 4L holes and 6L islands" (Fig. S2b), so mixed thickness is invoked to explain an odd film's notch; the 6L notch is "larger and more obvious". The 5L edge at 88 meV is 2.4 times the 3L value and about 70 % of the 6L value. The parity contrast therefore weakens with thickness: the ratio of an even-layer width to the odd neighbour is 135/36 = 3.8 (2L/3L) and 147/36 = 4.1 (4L/3L) for 2 to 4 layers, against 123/88 = 1.4 (6L/5L) for 5 and 6 layers. One film per thickness, and the mixed-thickness fractions grow with thickness (Fig. S2).

**Literature.** Not needed.

**Alternatives.** Mixed thickness (the SI says so for 5L); a smooth thickness trend.

**Standard practice.** Replication on a second film (P-20); area fractions (P-28).

**Strongest reading.** A weaker odd-even contrast persists at 5L and 6L, with mixed-thickness regions invoked by the authors to explain the 5L notch.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4e, f; SI part D; Fig. S2b
- **Would settle it:** area fractions of each layer number in the ARPES spot and a second 5L and 6L film.
- **Summary:** the contrast weakens to 88 against 123 meV, and the SI explains the 5L notch by mixed thickness.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-05
- Registry changes made in this phase: none
