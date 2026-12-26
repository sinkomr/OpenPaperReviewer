# Phase 3: Scrutiny, group B: Bulk bands

### B-01: Three-dimensional bulk bands

**Check.** Fig. 2(a) shows bands moving by several hundred meV between kz = 0 and 0.5; earlier work agrees [C-001, C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)
- **Summary:** The calculated bands disperse strongly in kz.

### B-02: Inner Rashba-like branch

**Check.** Fig. 2(b) shows this; Ref. [22] measured the branch crossing at M at binding energy 520 meV [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(b); C-008
- **Summary:** Matches the calculation shown and an earlier measurement.

### B-03: 56 eV data against Γ-plane bands

**Check.** Both Rashba-like branches appear at the calculated places by eye; no overlay or dispersion fit is given. With V0 = 10.5 eV [C-001] and an assumed work function of 4.5 eV, 56 eV gives kz = 0.04 (2π/c), close to Γ. The momentum rescaling (A-07) limits how tight the comparison can be.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b, c); C-001
- **Summary:** Qualitative match; independent estimate puts 56 eV near the Γ plane.

### B-04: Rashba branches over a broad hν range

**Claim (verbatim).** "in the hν-dependent measurements, the Rashba-like branches remain well defined over a broad photon-energy range rather than exhibiting pronounced energy shifts" (p. 3)

**Check.** The main text shows E–k spectra of the KL sample only at 56 and 18 eV. The series that would show this is in the supplement, described as Fermi-energy kx–kz maps, which would not by themselves show energy positions below EF. Cannot be judged from the material available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** Supply E–k cuts of the branches across 18–120 eV with fitted peak energies.
- **Summary:** The evidence is in supplementary material that was not supplied.

### B-05: 18 eV data against A-plane bands

**Check.** The steep bands of Fig. 2(e) resemble Fig. 2(d). V0 = 10.5 eV [C-001] gives kz = 0.46 at 18 eV, and Ref. [7] places 17–20 eV near A [C-012].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d, e); C-001; C-012
- **Summary:** Visual agreement, and independent kz estimates put 18 eV near A.

### B-06: Steep bands at EF

**Check.** Read at 300 dpi, Fig. 2(e) has one crossing at kx ≈ −0.34 and one at −0.44 (green arrow, discussed separately); the "two bands" are evidently the ±kF pair, visible in Fig. 4(d). The wording "remain approximately parallel" that follows is hard to match to a V shape. No uncertainty on kF.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(e), 4(d)
- **Summary:** The ±0.34 crossings are visible; no uncertainty given.

### B-07: Prior difficulty per Ref. [15]

**Claim (verbatim).** "and were previously difficult to distinguish experimentally [15]" (p. 4)

**Check.** Only the abstract of Ref. [15] could be read; it reports that bulk bands agree with calculations and says nothing about difficulty with these bands [C-009]. No open copy was found.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-009
- **Would settle it:** Read the full text of Ref. [15] (paywalled; no open copy found).
- **Summary:** Full text of the cited source was not accessible.

### B-08: Local intensity dips

**Claim (verbatim).** "A closer inspection of the datasets reveals slight local reductions in spectral intensity, highlighted by the orange arrows in Figs. 2(c) and (e)" (p. 4, Fig. 2(c, e))

**Check.** Some arrows sit at visibly weaker stretches of a band. No momentum- or energy-distribution curve, or intensity-along-band trace, is shown, and the images are FFT-filtered. Established: intensity varies along the bands near the arrows. Not shown: that each arrow marks a reduction beyond the smooth matrix-element variation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c, e)
- **Would settle it:** Plot the fitted spectral weight along each branch through the arrowed points.
- **Summary:** Dips are only pointed to on images; no line profiles.

### B-09: Intensity dips attributed to hybridization

**Claim (verbatim).** "suggests that the steep bands in yellow intersect the inner Rashba-like branch at the orange arrows in Fig. 2(c), which can lead to a suppression of spectral weight [34]" (p. 4; summary ("band hybridization effects"))

**Internal evidence.** The yellow bands are kz = 0.5 states and the inner Rashba-like branch is the kz = 0 (purple) set (Fig. 2a colour scale). Bulk states with different kz are different crystal momenta, so Bloch's theorem forbids a matrix element of the crystal Hamiltonian between them: a crossing in this projected plot is not an anticrossing and opens no gap. kz broadening in photoemission adds intensity from different kz; it does not mix the initial states. The argument for Fig. 2(e) (crossings between yellow bands and both branches) has the same problem.

**Literature.** Ref. [34] is a study of substrate–film hybridization in graphene on Ir(111); only its abstract was read [C-010]. It cannot supply a mechanism for bands at different kz.

**Alternatives.** Matrix-element modulation along a band; a real anticrossing between bands at the same kz (none is identified); surface resonances, since the surface breaks kz conservation (not argued and not calculated for these points). The paper excludes none of them.

**Standard practice.** Hybridization is normally shown by a gap or back-bending between bands of equal momentum, in calculation at the same kz and in data by line cuts (P-5). (P-5, P-10)

**Strongest reading.** Intensity varies near points where the projected kz = 0 and kz = 0.5 bands overlap in (E, kx).

**Severity.** The dips are "slight local reductions" (p. 4) and the attribution is hedged there ("suggests", "can lead to"). The abstract does not make it, and the bulk dispersion results (p. 4, "Overall") do not rest on it. The summary clause on "band hybridization effects" needs correcting; no other conclusion changes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a) colour scale; p. 4
- **Would settle it:** Calculate the bands at the single kz probed (or a surface spectral function for KL) and show a gap or weight loss at the arrowed (E, k).
- **Summary:** Crossings between bands at different kz cannot hybridize; no other mechanism is shown.

### B-10: Green-arrow band as mixed surface–bulk

**Check.** Fig. 4(a) shows feature (1) dispersing steeply into the continuum near the same kx; Ref. [23] finds the KL arc merging into bulk states [C-007]. The statement rests on calculation; the data alone do not separate the two.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a); C-007
- **Summary:** Calculation here and in Ref. [23] gives a mixed KL arc there.

### B-11: Overall bulk agreement

**Check.** At 56 and 18 eV the main dispersions correspond by eye. The claim is limited to two photon energies and allows shifts. The shifts are not quantified and the region near −1 eV at A is weak, as the paper says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b–e)
- **Summary:** Holds qualitatively for the two energies shown.

### B-12: kz assigned to photon energies

**Check.** The paper gives no inner potential. With V0 = 10.5 eV from Ref. [3] [C-001] and a work function of 4.5 eV (assumed), kz = 0.512·sqrt(hν − 4.5 + 10.5) Å⁻¹ gives, folded in units of 2π/c: 18 eV 0.46, 22 eV 0.34, 26 eV 0.16, 56 eV 0.04. So 26 eV is on the Γ side and 18 eV near A, as stated. Over V0 = 8.5–12.5 eV, 18 eV stays at 0.33–0.46 and 26 eV ranges from 0.25 to 0.07. The paper should state V0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-011
- **Summary:** Holds with a literature inner potential that the paper does not quote.

## Group B summary

- Verdicts: 8 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-05, B-12
- Registry changes made in this phase: none
