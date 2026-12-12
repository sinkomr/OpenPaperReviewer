# Group D: Optical response

Passages re-read: II.A (optics paragraph, p. 2), III.D (pp. 5-8), IV (p. 9), V (p. 10), Figs. 4, 5, S6. References read for this group (Phase 4): [46] (C-001), [52] (C-002), [51] (C-003), [53] (C-004, abstract), [6] (C-009).

### D-01: Far-infrared plasma edge

**Check.** Fig. 4(a) shows R falling from about 0.8 at 130 cm⁻¹ to a minimum near 0.38 around 300 cm⁻¹ at all temperatures, with a loss-function peak at 230-280 cm⁻¹ (inset). The edge sits close to the 130 cm⁻¹ lower limit and to the phonons at 130-150 cm⁻¹, but it is clearly resolved.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: ω_p^scr rises on cooling (230 to 278 cm⁻¹), unlike GdPtBi

**Check.** Fig. 5(b) gives ω_p^scr ≈ 29 meV (234 cm⁻¹) at 295 K and 34.5 meV (278 cm⁻¹) at 5 K, matching the text, and the loss-function peaks in Fig. 4(a) move the same way. [46] reports for GdPtBi that the Drude mode "loses its spectral weight in accordance with decreasing ν_pl^scr at T → 0" (C-001), so the opposite trend is confirmed. A related sentence (p. 7) calls the DyPtSb plasma frequencies "slightly larger, but of the same order" as GdPtBi's; [46] gives an unscreened ν_pl ≈ 300 cm⁻¹ at 10 K, against about 1450 cm⁻¹ (180 meV) here, roughly five times larger. That wording is loose but affects no conclusion.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-03: A single Drude term

**Check.** One Drude term plus Lorentz oscillators fits the 5 K spectrum (Fig. 4(b) inset). A single effective Drude term is standard when carriers cannot be separated optically, and the paper notes that Hall data indicate several carriers at low temperature. The justification "hole-dominated transport above 50 K" refers to Hall data that are fitted only up to 50 K; this is a loose justification, not a reason to doubt the method.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-04: Optical σ_dc reproduces the trend of transport σ_dc

**Check.** Fig. 5(a): both curves fall from 300 K to a minimum near 35 K and rise below; the optical values are about 0.16 vs transport 0.22 kΩ⁻¹ cm⁻¹ at 300 K and both about 0.12-0.13 near 35 K. Recomputed with Eq. (3) in practical units, σ_dc = ω_p²/(60γ) with ω_p ≈ 1452 cm⁻¹ and γ ≈ 260 cm⁻¹ gives about 135 Ω⁻¹ cm⁻¹ at 5 K, as plotted. The claim says the transport trend is "more pronounced", which is what the figure shows. Whether the dc value was used to anchor the low-frequency Kramers-Kronig extrapolation is not stated (P-20); if it was, the agreement is partly built in.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-05: ω_p and ω_p^scr increase on cooling

**Check.** Fig. 5(b) shows both increasing monotonically on cooling with error bars smaller than the change (ω_p 150 → 180 meV). How the error bars were obtained and how ω_p depends on the low-frequency extrapolation and on the Drude-phonon overlap near 130-150 cm⁻¹ are not stated (P-20, P-21). The trend is also visible directly in the loss-function peak (Fig. 4(a) inset), which does not depend on the Drude fit.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-06: ω_p and γ account for σ_dc and ρ(T), as in HoPdBi

**Claim (verbatim).** "the scattering rate γ ... also increases upon cooling and stabilizes below 35 K. According to Eq. 3, the combined evolution of ωp and γ accounts for the characteristic temperature dependence of σdc and, correspondingly, ρ, in agreement with the transport data and with similar behavior reported for HoPdBi [6]." (III.D, p. 7)

**Internal evidence.** σ_dc in Fig. 5(a) is computed from ω_p and γ through Eq. (3), so that it "accounts for" the optical σ_dc is by construction; the comparison with transport is the test, and it agrees in trend but not in size above 100 K (about 35 % lower at 300 K; D-04). A scattering rate that increases on cooling (about 150 → 260 cm⁻¹) is unusual and is not explained.

**Literature.** [6] (C-009, full text) reports for HoPdBi a resistivity that "increases with decreasing T until it reaches 2.5 mΩcm value at T = 40 K" and then falls, analysed as two parallel conduction channels; [6] contains no optical data. So [6] supports the similarity of ρ(T), not the optical decomposition.

**Alternatives.** Uncertainty in γ from fitting a Drude whose width lies near the 130 cm⁻¹ cut-off; no alternative low-frequency model is shown.

**Standard practice.** Fit ranges, alternative models, and how ω_p and γ depend on the extrapolation (T-OPTICAL-SPECTROSCOPY 4, 8; P-21).

**Strongest reading.** The Drude parameters give a σ_dc(T) with the same trend as the transport data; the HoPdBi comparison concerns only ρ(T).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a),(b); C-009
- **Would settle it:** Drude fits repeated with different low-frequency extrapolations, showing the spread of γ(T) and ω_p(T).

### D-07: No clear linear-in-frequency σ1 at low energy

**Claim (verbatim).** "In contrast to the characteristic feature of three-dimensional Dirac and Weyl semimetals, the optical conductivity of DyPtSb does not exhibit clear linear-in-frequency behavior at low energy." (Abstract; III.D, p. 6)

**Internal evidence.** Fig. 4(b) and its inset: between about 300 and 2000 cm⁻¹, σ1 is low (roughly 20-60 Ω⁻¹ cm⁻¹), falling from the Drude tail and then nearly flat, before rising steeply above about 3000 cm⁻¹. There is no linear region in the 130-800 cm⁻¹ window where GdPtBi shows one. The measured range starts at 130 cm⁻¹, so the lowest part of the GdPtBi window (50-130 cm⁻¹) is not covered, and the Kramers-Kronig extrapolation is not described (P-20).

**Literature.** [46] reports for GdPtBi σ1 "almost perfectly linear in frequency over a broad range from 50 to 800 cm⁻¹ (∼ 6 – 100 meV) for T ≤ 50 K" (C-001), and [52] reports two ω-linear components in TaAs (C-002). The contrast drawn is accurate.

**Alternatives.** The statement is an observation; whether the absence means anything is D-08.

**Standard practice.** Showing the result is robust to the Kramers-Kronig extrapolations (P-20) would be good; the absence of linearity is plain in the spectra shown.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-08: Absence of power law means no three-fold crossings

**Claim (verbatim).** "The absence of such power-law behavior suggests that DyPtSb lacks the three-fold band crossings present in GdPtBi." (III.D, p. 6)

**Internal evidence.** The basis is D-07 and the MBJGGA band order. The paper's own GGA and FM calculations put DyPtSb near or at band inversion (E-03, E-04), with E_F at the Dirac point in GGA.

**Literature.** In [46] the linear σ1 arises from transitions near triple points lying close to the chemical potential (C-001); a linear interband σ1 is Pauli-blocked below 2|μ|. With a hole density of order 10¹⁸ cm⁻³ (B-09), E_F could lie tens of meV from any crossing, which would push the onset of a linear interband contribution up toward several hundred cm⁻¹, where σ1 is dominated by the Drude tail and the broad L1 oscillator.

**Alternatives.** Crossings away from E_F, masked by Pauli blocking and by the Drude and L1 contributions; nothing in the paper excludes this.

**Standard practice.** Computing σ1(ω) from the band structure, as [46] did, and comparing with the data (T-FIRST-PRINCIPLES 7; P-34).

**Strongest reading.** The optical data show no sign of GdPtBi-like transitions near triple points in the measured window; this does not establish that such crossings are absent.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); Sec. IV; C-001
- **Would settle it:** σ1(ω) calculated from the band structure at the measured carrier density and compared with Fig. 4(b).

### D-09: Dirac/Weyl expectation W_D ∝ ω_p² ∝ T², observed in Cd3As2 and TaAs

**Claim (verbatim).** "In a three-dimensional Dirac or Weyl semimetal (m∗ ∝ T ) close to charge neutrality, thermal excitation of electron-hole pairs yields n(T ) ∝ T³ [56]. The resulting Drude spectral weight is therefore expected to follow WD ∝ ωp² ∝ T² [57–59], as experimentally observed for the well known Dirac semimetal Cd3As2 [51] and the Weyl semimetal TaAs [52]." (III.D, p. 8)

**Internal evidence.** Citation claim; the scaling follows from n ∝ T³ and m* ∝ T for a linear band at charge neutrality.

**Literature.** [51] (C-003, full text): for Cd3As2 films, "The Drude weight exhibits a quadratic temperature dependence", supporting the statement for Cd3As2. [52] (C-002, full text): for TaAs, the T² law is for the Drude width ("The width of the Drude peak decreases upon cooling, following a T² temperature dependence"), while Ω_p only "decreases slowly as the temperature is lowered"; [52] does not report W_D ∝ T². [56]-[59] were not opened in this run.

**Alternatives.** Not applicable.

**Standard practice.** Citing each source for what it reports.

**Strongest reading.** The T² Drude weight is observed in Cd3As2 [51]; in TaAs [52] the plasma frequency decreases on cooling, but the reported T² law concerns the scattering rate.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-003
- **Would settle it:** Replacing [52] as a source for the T² Drude weight, or restating what [52] reports.

### D-10: Evidence argues against a dominant massless-Dirac contribution

**Claim (verbatim).** "the absence of a Dirac-like optical power law, the opposite trend of ωp , and the multi-band Hall response argue against a dominant massless-Dirac contribution." (III.D, p. 8)

**Internal evidence.** Three lines are offered. (1) No linear σ1 (D-07, supported), whose inference is weakened by Pauli blocking (D-08). (2) The ω_p trend: the T² law (D-09) holds only for E_F at the node. With n ~ 10¹⁸ cm⁻³ (B-09), a doped Dirac system would have a nearly temperature-independent ω_p at low T, so the observed rise on cooling neither fits nor clearly excludes it. (3) Multiband Hall response: Dirac and Weyl materials are often multiband, so this line does not discriminate, and B-09 is itself unsupported. The paper concedes that "Dirac-like contributions cannot be excluded".

**Literature.** C-001 and C-002 confirm that clear Dirac/Weyl optical signatures (linear σ1) were seen in GdPtBi and TaAs, and none appears here.

**Alternatives.** Dirac or Weyl crossings away from E_F, with the low-energy response dominated by trivial pockets; not excluded.

**Standard practice.** A direct probe of the bands near E_F (quantum oscillations with Berry-phase analysis, ARPES) or a calculated σ1 at the measured carrier density (P-8, P-34).

**Strongest reading.** The optical data give no evidence of a massless-Dirac contribution at the Fermi level in the measured window; they do not exclude Dirac or Weyl nodes away from E_F.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(b), 5(b); C-001; C-002
- **Would settle it:** σ1(ω) calculated from the band structure at the measured hole density, or quantum-oscillation phase analysis.

### D-11: Absorption band at 2.4 eV "serves as an estimate for the energy gap"

**Claim (verbatim).** "Real part of the optical conductivity σ1 at 5 K with a broad absorption band centered at around 2.4 eV, which serves as an estimate for the energy gap Egap ." (Fig. S6 caption, SI p. 6)

**Internal evidence.** Methods state the measured range is 130-18000 cm⁻¹ (0.02-2.23 eV). In Fig. S6 the data markers end near 17800 cm⁻¹ and the curve continues to 25000 cm⁻¹; the maximum near 19500 cm⁻¹ (2.4 eV) lies beyond the measured range and so comes from the model or extrapolation. Calling the peak of a broad interband band "the energy gap" conflicts with the paper's own description of DyPtSb as a narrow-gap system (27 meV MBJGGA, Sec. IV; abstract) and with the onset of interband absorption near 3000 cm⁻¹ (about 0.4 eV) in Fig. 4(b).

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** An energy gap is taken from an absorption onset with a stated procedure, not from a band maximum, and only within the measured range (T-OPTICAL-SPECTROSCOPY 2; P-3, P-26).

**Strongest reading.** The extrapolated σ1 has a broad interband maximum near 2.4 eV; this is not a band-gap estimate.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S6; II.A (range 0.02-2.23 eV); Sec. IV (27 meV gap); Fig. 4(b)
- **Would settle it:** Removing the "E_gap" label, or measuring σ1 beyond 2.23 eV (e.g. ellipsometry) and defining the quantity.

### D-12: Better described as a low-carrier narrow-gap semimetal or semiconductor-like state

**Claim (verbatim).** "Therefore, DyPtSb is better described in terms of a low-carrier, narrow-gap semimetal or semiconductor-like state, consistent with theoretical optical results for Li- and Sb-based half-Heusler compounds [53, 54] and with the electronic structure calculations in Sec. IV." (III.D, p. 8)

**Internal evidence.** "Low-carrier" is supported: n of order 10¹⁸ cm⁻³ from the high-field Hall slope (recomputed in B-09) and a small ω_p. "Narrow-gap semimetal or semiconductor-like" allows almost any small-gap or zero-gap state and so is hard to test. The optical trend is not semiconductor-like: ω_p rises on cooling (D-05), which thermally activated carriers would not produce. Fig. S6 labels a 2.5 eV "E_gap" (D-11).

**Literature.** [53] (C-004, abstract only): GGA calculations for TiCoSb, ZrCoSb and HfCoSb, which are "optically non-metallic" with an "optical band gap being around 1 eV" and "high reflectivity at the infrared region". These are non-magnetic 18-electron semiconductors with a gap far larger than DyPtSb's. Their optical response "resembling" DyPtSb is a loose analogy. [54] (LiSnAl, LiSiIn) was not opened.

**Alternatives.** A doped, possibly band-inverted semimetal in which a scattering rate that rises on cooling dominates ρ(T); not excluded.

**Standard practice.** A testable statement would name the state (gap sign and size, E_F position) and compare a computed σ1 or carrier density with the data (P-8, P-26).

**Strongest reading.** DyPtSb is a low-carrier conductor (about 10¹⁸ cm⁻³) with a small Drude weight; whether it has a small gap or a small band overlap is not determined by the data.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Figs. 4(b), 5(b); Fig. S6; C-004
- **Would settle it:** An activation analysis of ρ(T) and n(T), or a calculated σ1 at the measured carrier density, deciding between a small gap and a small overlap.

## Group D summary

- Verdicts: 6 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07 (E-07), D-10 (F-03)
- Registry changes made in this phase: original D-10 split into D-10 (against a dominant massless-Dirac contribution) and D-12 (low-carrier narrow-gap semimetal or semiconductor-like); registry updated.
