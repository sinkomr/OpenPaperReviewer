# Group D

### D-01: STM window is the ARPES spin-orbit gap

**Claim (verbatim).** "A direct comparison between our dI/dV spectra and reported ARPES band structures [12] reveals a clear correspondence between the 300–500 meV STM gap and the spin-orbit-induced bulk ARPES gap" (Sec. II, p. 7)

**Internal evidence.** The window (about 300–500 meV) and the ARPES Dirac-like dispersion near 0.4 eV above E_F overlap. The paper's own bulk DFT (inverted gap about 0 to +0.1 eV at Γ), shifted by the roughly 180 meV the paper quotes from ARPES (p. 3), would place it near 0.2–0.3 eV instead. The paper notes that a rigid shift is needed and that the calculated gap is smaller than measured (p. 9).

**Literature.** Li et al. report Dirac-like bands at about 0.4 eV above E_F with a single cone across the bulk gap [C-001].

**Alternatives.** Sample-to-sample doping differs, so energies from another crystal need not carry over.

**Standard practice.** One alignment for all features (P-15).

**Strongest reading.** The window is a plausible counterpart of the ARPES gap.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: Fig. 4
- **Would settle it:** ARPES on the same crystals, or DFT alignment shown.
- **Summary:** Energies overlap ARPES but not the paper's own shifted DFT.

### D-02: Feature at 420 meV matches the ARPES Dirac point

**Claim (verbatim).** "a secondary, ∼ 50 meV gap centered at ∼ 420 meV, which matches the energetic position of the gapless Dirac point observed in pump-probe ARPES [12]" (Sec. II, p. 7)

**Internal evidence.** A minimum at 423 meV is visible at 9 K. Calling it a 50 meV gap is not established (B-04).

**Literature.** Li et al. place the Dirac-like crossing at about 0.4 eV [C-001].

**Alternatives.** Agreement between different crystals may be partly fortuitous, given the quoted 320–420 meV spread.

**Standard practice.** Same-crystal comparison.

**Strongest reading.** A spectral minimum lies at the energy where ARPES reports the Dirac point.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Fig. 3b; C-001
- **Would settle it:** ARPES and STS on the same batch.
- **Summary:** Position agrees; the gap part is not established.

### D-03: E_F gap from AFM folding and hybridization

**Claim (verbatim).** "We attribute the former gap to the AFM Brillouin zone folding and hybridization." (abstract; p. 9)

**Internal evidence.** The attribution rests on Fig. 4 and the E_F dip's temperature trend. The calculated gap is at Γ only; other momenta carry states in the same range, so no gap in the momentum-integrated density of states is shown. Calculation: with the roughly 180 meV shift the paper quotes (p. 3; p. 7 says a shift is needed), the arrow at about −140 meV lands near +40 meV, about 55 meV from the measured dip at −15 meV (reading error ±30 meV): close, not exact. The same shift puts the calculated surface crossing (about +100 meV) near 280 meV, against 420 meV measured.

**Literature.** Li et al. expect folding along k_z below T_N but could not identify it in their data [C-001]; an ARPES preprint reports bulk bands changing across T_N as expected from AFM folding [C-005], which supports such reconstruction in the bulk; another reports broadened bands in the AFM state [C-006].

**Alternatives.** Surface-state or impurity-band features; a correlation or disorder dip pinned at E_F; set-point effects. None is tested.

**Standard practice.** Integrated DOS with stated alignment (P-5, P-15).

**Authors' reply from the paper.** The Γ gap appears only with AFM order (Fig. 4b,d), near E_F after the hole-doping shift (pp. 3, 7), and the measured dip fades on warming (Fig. 3). This makes the attribution plausible; it does not show a dip in the integrated density of states.

**Strongest reading.** AFM-induced band reconstruction is a plausible origin of the temperature-dependent E_F dip.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 4, pp. 3, 7; C-001; C-005
- **Would settle it:** Integrated surface DOS reproducing dip position, width and temperature change with one shift.
- **Summary:** A plausible explanation; a gap at Γ alone does not establish it.

### D-04: Mirror protection in ideal AFM-b

**Check.** With moments along b, the mirror perpendicular to them survives on (001) and protects a Dirac crossing, displaced off Γ; Li et al. derive this and compute a mirror Chern number [C-001]. The claim is worded for the ideal case. Whether that case holds on the measured surface is part of D-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Established symmetry result for the ideal case.

### D-05: SnTe: atomic defects break a mirror and open an edge-state gap

**Claim (verbatim).** "it was shown that intrinsic atomic defects locally and randomly break the mirror symmetry and, as a result, open a band gap in the topological edge states." (Sec. II, p. 10)

**Internal evidence.** Citation only.

**Literature.** Jing et al. report this for one-dimensional edge states of a two-dimensional crystalline insulator (bilayer SnTe), protected by time-reversal combined with the z → −z film mirror, in a non-magnetic system, with gaps at edge defects [C-002].

**Alternatives.** Not applicable.

**Standard practice.** Transfer to a different symmetry and dimension needs its own argument.

**Strongest reading.** Defects can gap mirror-protected edge states in SnTe films.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** A calculation for vacancies on this (001) surface.
- **Summary:** Source concerns 1D edge states and a different mirror.

### D-06: 50 meV gap from vacancy-lifted mirror protection

**Claim (verbatim).** "The characteristics of the 50 meV gap point toward the lifting of mirror-symmetry protection by Sn vacancies and mass-gapping the Dirac point" (abstract; p. 10)

**Internal evidence.** No measurement varies vacancy density or moment direction, and no calculation includes vacancies. The gap itself is not established (B-04). The moment direction is not measured: Pakhira et al. describe three in-plane domains [C-003], and only moments normal to a mirror give the protection that vacancies are said to lift. Calculation (symmetry): a surface Sn site in R-3m has 3m symmetry, so an isolated vacancy keeps the mirrors through it; breaking comes only from the arrangement of several.

**Literature.** Li et al. compute a Γ gap below 1 meV when the moments lie along c, with all vertical mirrors broken [C-001]. That is not the in-plane case, but it indicates the scale of the exchange coupling to these states, more than 50 times below 50 meV. Their ARPES saw no change across T_N. Jing et al. concern a different setting [C-002].

**Alternatives.** A gapless cone (V-shaped minimum); a bulk hybridization gap, which the paper does not exclude; spatial or tip-related changes.

**Standard practice.** Moment direction, vacancy calculation and gap size estimate (P-16).

**Strongest reading.** Vacancy-induced mirror breaking is a hypothesis that the data do not test. The paper words it as what the characteristics 'point toward' and says hybridization cannot be excluded, but its summary calls the evidence strong.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Fig. 3b, pp. 10-13; C-001; C-003
- **Would settle it:** Gap size against local vacancy density, plus slab DFT with vacancies and measured moment direction. No dependence, or a calculated gap of about 1 meV, would falsify it.
- **Summary:** No test of the mechanism, unestablished gap, implausible size unexplained.

### D-07: ARPES absence of splitting favours a mass gap

**Claim (verbatim).** "The absence of shadow bands or Dirac cone splitting in ARPES is consistent with this picture, suggesting the 400 meV feature is more likely a mass gap induced by the local lifting of symmetry protection." (Sec. II, p. 10)

**Internal evidence.** The argument is inference from another study. The paper adds a symmetry argument (p. 10): surface states depend only on in-plane momentum at an interface that already breaks translation along c, so folding along c is unlikely to split them. That is a fair point against folding of the surface states themselves, but not against hybridization with folded bulk bands, which the paper says it cannot rule out (pp. 12–13), and it does not make the ARPES null evidence for a mass gap.

**Literature.** Li et al. state that they did not identify folding effects in the bulk bands because of low spectral intensity, and also saw no change, so no gap, in the Dirac states within resolution [C-001].

**Alternatives.** Absence of shadow bands at low intensity is expected with or without folding. The same null applies to the mass gap, which at 50 meV would exceed the 19 meV resolution.

**Standard practice.** An argument must use the null result for both hypotheses.

**Strongest reading.** ARPES shows a single Dirac-like cone; it does not discriminate in favour of a mass gap.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** High-resolution ARPES across T_N with enough intensity to test folding.
- **Summary:** The cited data could not see folding and saw no gap either.

### D-08: STS suggests no bulk states in the window

**Claim (verbatim).** "Our STM dI/dV spectra, characterized by sharp band edges and a dramatically suppressed DOS in the 300-500 meV range, suggests a lack of bulk states in this energy window" (Sec. II, pp. 11-12)

**Internal evidence.** Low conductance at 300–500 meV is clear. STS samples large in-plane momenta weakly. Calculation (WKB, assumed work function 4.5 eV): κ(k) = (κ0² + k²)^1/2 with κ0 = 1.09 Å⁻¹ and k_M = 2π/(√3 a) = 0.86 Å⁻¹ gives κ_M = 1.39 Å⁻¹; the relative sensitivity exp[−2(κ_M − κ0)z] is about 0.09, 0.05 and 0.015 for tip heights 4, 5 and 7 Å.

**Literature.** A hybrid-functional calculation does find a gap [C-004], though in a ferromagnetic configuration with U = 7 eV, so it supports the conclusion only indirectly.

**Alternatives.** M-point states present but nearly invisible to the tip.

**Standard practice.** Sensitivity to momentum should be considered (P-5).

**Strongest reading.** Few states with small in-plane momentum lie in the window.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** Quasiparticle interference or inverse photoemission near M.
- **Summary:** Tunneling is weakly sensitive to M-point states.

### D-09: Inhomogeneity hides the gaps from ARPES

**Check.** Offered as a possibility. It depends on region-to-region shifts shown only in Figs. S4-S5. The E_F dip is also hidden from conventional ARPES by its position just above or at the hole-doped E_F.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Would settle it:** Figs. S4-S5 and the ARPES-spot-averaged spectrum.
- **Summary:** Depends on unavailable figures.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04, D-06
- Registry changes made in this phase: none
