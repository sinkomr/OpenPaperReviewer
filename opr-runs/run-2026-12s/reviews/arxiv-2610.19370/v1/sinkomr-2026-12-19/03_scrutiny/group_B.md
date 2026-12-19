# Group B: Valence band at the Γ point

### B-01: Odd-layer VB is sharp and parabolic

**Check.** Fig. 2f and 2h show a parabolic VB for 1L and 3L, with a yellow parabola fitted to the second-derivative panels; the apex is near -0.15 eV (1L) and -0.17 eV (3L) (±0.02 eV). Fig. S5a, b show the same up to 300 K. The 1L panel shows two nested bands, so "two hole-type VBs" (p. 4) agrees with the figure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2f, h show a sharp parabolic VB for 1L and 3L.

### B-02: Even-layer VB broadens and shows a notch at its top

**Claim (verbatim).** "for the even-layer (2L and 4L) TiSe2, the spectra of the VB significantly broaden and open a distinct notch at the VB top, indicated by the magenta arrows in Figs. 2(g) & 2(i)" (Results, p. 4)

**Internal evidence.** In Fig. 2g and 2i the VB of the 2L and 4L films is diffuse near the apex, and the second-derivative images show two nested parabolas in which the upper one is weak and ends near -0.1 eV (±0.03 eV, at the magenta arrow), against -0.15 to -0.17 eV for 1L and 3L. The suppression of intensity at the top is visible in the images, repeated for 2L and 4L (and, more weakly, 6L, Fig. S4d), and the temperature series in Fig. 3a shows it vanishing on warming. The images have no stated common intensity scale or normalisation, there are no EDC or MDC cuts at 10 K with uncertainty that quantify a "dip" against the lines either side of it, and "notch" is not defined as a number (depth, width). Fig. 3b shows EDCs at Γ with Lorentzian fits; the 10 K curve has no separate marked feature.

**Literature.** Not needed for the observation.

**Alternatives.** (i) A CDW-related hybridization of the VB at Γ with folded bands (B-04): the same films show folding. (ii) Two interlayer-split VB subbands in 2L and 4L (a bonding and an antibonding combination, with the upper one weak at the apex); the paper treats interlayer hopping as "relatively weak" (p. 9) without a measurement. (iii) Mixed thickness. None is excluded by a measurement in the paper. These bear on the interpretation (B-03, F-01), not on whether the spectral difference exists.

**Standard practice.** A quantitative claim of a "notch" would normally show EDCs or MDCs, normalised, with the dip depth against a model without it (P-9, P-10, P-11). A missing quantification is a note, not a reason to lower the verdict for an observation that is visible in two films and in the temperature series.

**Strongest reading.** In 2L and 4L, the VB spectral weight at the top of the band near Γ is reduced relative to 1L and 3L, and the VB is broader; this change disappears when the film is warmed to 250-300 K (D-01).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g, i; Fig. 3a, b; Fig. S4d
- **Summary:** the even-layer VB shows visibly reduced weight at the apex; not quantified, one film per thickness.

### B-03: The notch means extra free holes

**Claim (verbatim).** "this opening notch may suggest the non-full-filling of VB and the formation of extra free holes, compared to the full-filling VB of odd-layers." (Results, p. 4; Abstract "extra holes (notched VB)")

**Internal evidence.** The VB apex of every film lies below E_F: about -0.1 eV (2L, 4L) and -0.15 to -0.17 eV (1L, 3L), read from Fig. 2f-i (±0.03 eV). A band entirely below E_F is full; a loss of ARPES intensity at its top does not by itself mean that those states are empty. Free holes would need VB states above E_F, which would show as a Fermi crossing or as a hole pocket in the VB near Γ; none is seen in any map. The paper's own model has the VB top below E_F as well (E_v = -2k^2 - 0.2 with E_F = 0, SI Fig. S7), and in the model the weight at the top is removed by hybridization with the CB, so the model does not contain free holes either. No carrier count, no Luttinger count of the CB pocket area against layer number, and no transport measurement is given.

**Literature.** [22] and [25] treat the excitonic insulator as a hybridization of occupied and empty bands: the exciton order lowers the VB spectral weight and backfolds it, with no free holes needed.

**Alternatives.** Interlayer hybridization, the CDW (B-04), line-shape effects, or photoemission matrix-element changes with stacking: all would change the apex weight without making holes.

**Standard practice.** A claim of free holes needs a hole count (Luttinger area, Hall effect, or the VB crossing E_F) (P-12, P-29). The sentence is hedged ("may suggest"), but it is then taken as the basis of the exciton claim in the abstract ("the extra holes (notched VB)").

**Strongest reading.** The VB apex region has reduced spectral weight; there is no evidence of free holes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2g, i (VB apex at about -0.1 eV, below E_F); SI Fig. S7; p. 4
- **Would settle it:** a carrier count by layer number (area of the CB Fermi pocket and of any VB pocket, with the temperature dependence), or a transport measurement of the hole density.
- **Summary:** the VB apex is below E_F, so spectral-weight loss there is not shown to be free holes.

### B-04: Band folding from 2L to 4L indicates 2 x 2 CDW order

**Check.** Fig. 2c-e show the VB intensity replica at M (green "folding" arrows) for 2L, 3L, 4L and Fig. S6 shows it weakening with temperature and vanishing at 200-250 K. This is the established signature of the 2 x 2 CDW in TiSe2 films (refs [16], [17], [28]; [28] opened at abstract level only). The paper reads it correctly; the CDW temperature of 200-250 K is higher than in the bulk (190 K, C-004) and the paper does not discuss why.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the folded VB at M in 2L-4L is the standard 2 x 2 CDW signature.

### B-05: A CDW can still exist in 1L

**Claim (verbatim).** "Although the band folding is absent in 1L TiSe2, our later band structure calculation suggests that the CDW state can still exist in 1L limit." (Results, p. 4)

**Internal evidence.** Fig. 4c shows a calculated CDW gap in 1L next to the ARPES image. The calculation is a mean-field projection of an intralayer interaction onto the lowest two bands (Methods, p. 11); its strength is not given and the CDW state is not compared with a no-CDW calculation that fails to describe the ARPES. The ARPES of 1L shows no folded VB (Fig. 2b), which is what the experiment would give for a CDW. The paper states the absence of folding and offers interface suppression as a reason (p. 4), a hypothesis with no test.

**Literature.** [16] (Chen 2015) reports a CDW transition in single-layer TiSe2 on another substrate; [18] and [20] discuss substrate and doping dependence. None was opened [unverified].

**Alternatives.** A 1L film with no CDW (as the data show) or a CDW with different periodicity.

**Standard practice.** A claim about the presence of an order needs a signature in data (folded bands, a gap, STM modulation) (P-30).

**Strongest reading.** A model with an intralayer interaction chosen by the authors yields a CDW-type instability for 1L; the experiment does not show it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; Fig. 4c; p. 4
- **Would settle it:** a diffraction or STM measurement of the 2 x 2 modulation on the same 1L film.
- **Summary:** the 1L CDW rests on a model; the paper itself notes the folding is absent in the data.

### B-06: Depleted electrons transfer to the CB

**Claim (verbatim).** "the depleted electrons from the notch of VB have to transfer to the unoccupied state of CB" (Results, pp. 4-5)

**Internal evidence.** The argument is that charge conservation requires the weight lost at the VB apex to appear in the CB. ARPES spectral weight is not a charge count: a loss of weight at the apex that is regained at other energies or momenta of the same band (as in hybridization with folded bands and in the paper's own model, where the weight moves to the k + Q and k - Q CB states) leaves the occupation of both bands unchanged. In addition, the paper's own VB apex is below E_F (B-03), so the electrons at the apex are in occupied states and are not removed. No measurement of the CB filling versus layer number (Fermi pocket area) is shown; the 2L and 3L pockets are only shown over different momentum windows. "Unoccupied states of the CB" above E_F are not accessible to photoemission (C-05).

**Literature.** [22] describes the transfer of spectral weight between bands (backfolding), at fixed total density apart from a chemical-potential shift (Phase 4, C-002).

**Alternatives.** Redistribution of weight between energies; no net transfer.

**Standard practice.** A statement on charge transfer needs a count from the pocket areas or the integrated intensity in each band with matrix-element control (P-12, P-8).

**Strongest reading.** If free holes at Γ existed, the compensating electrons would be in the CB; no such free holes are shown (B-03), so the premise fails.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-03
- **Basis:** paper: Fig. 2g, i (apex below E_F); SI Figs. S7, p. 8 model; C-002
- **Would settle it:** Luttinger counts of the CB pocket area for each film, or a measured shift of the CB filling between 2L and 3L at the same temperature.
- **Summary:** weight lost at the apex of an occupied band is not shown to be a transfer of electrons to the CB.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-06
- Registry changes made in this phase: none
