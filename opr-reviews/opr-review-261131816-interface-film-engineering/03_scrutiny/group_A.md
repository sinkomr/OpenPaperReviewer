# Group A: Films and their characterization

### A-01: Sputter growth on TiN/200 mm wafers

**Check.** The growth platform and stack are stated (p. 3) and the device cross-section (Fig. 3a) shows the TiN/GeTe sequence. Growth recipes for GeTe1/GeTe2 are not given (deferred to a future publication; P-24), which matters for A-05 and E-05 but not for this statement.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Raman modes of α-GeTe

**Check.** Fig. 1b shows E and A1 bands near 80 and 120 cm−1 for GeTe1, GeTe2 and the reference film, at the positions expected for rhombohedral GeTe. Laser wavelength and power are not stated (P-36), and Raman alone does not distinguish the two films, but phase identification is routine.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: Off-centred planes in a reference film

**Check.** Fig. 1a (Fourier-filtered; the filtering is described, P-14) shows layered contrast in a reference film on SiO2. The image is of a reference film, not of GeTe1/GeTe2 or a device, and "consistent with" is a modest claim; the abstract of [30] (C-005) reports self-poled upward polarization in such films.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-04: XRD shoulders show tilted domains in GeTe1

**Claim (verbatim).** "On the other hand, in case of GeTe1 film, additional shoulders are visible close to the position of the (003) and (006) Bragg peaks of c-axis oriented α-GeTe(111). … They indicate the presence of a non-negligible fraction of rotated ferroelectric domains" (p. 3; Fig. 1d)

**Internal evidence.** In Fig. 1d (viewed at 300 dpi) the GeTe1 trace is broader on the high-Q side of (003) and carries a visible shoulder at (202) next to (006); GeTe2 does not. The assignment to (101)/(202) of crystallites whose c-axis is tilted 70° is crystallographically sound for a symmetric scan. The fraction is not quantified, and the paper does not say which films (thickness, substrate) were measured.

**Literature.** None needed for the indexing.

**Alternatives.** A broadening from strain or thickness differences could also widen the peaks, but a distinct shoulder at the (202) position is specific to tilted crystallites.

**Standard practice.** P-28: a pole figure or rocking curve would quantify the tilted fraction and confirm that the device films (10 nm on TiN) share it; optional for the qualitative statement.

**Strongest reading.** The XRD of the films measured shows a minority of crystallites with tilted c-axis in GeTe1 and essentially none in GeTe2.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d

### A-05: Domain orientation is "the main difference"

**Claim (verbatim).** "Therefore, the main difference between both deposition conditions stands in the orientation of the ferroelectric domains of α-GeTe crystallites." (p. 3)

**Internal evidence.** The same section says the two growth conditions yield "films with different compositions and properties", but no composition is reported for either film (P-25). Table 1 shows the mobility differs by 3.3× (74.25 vs 22.24 cm2 V−1 s−1) and the resistivity by 3.1× at similar carrier density. Neither difference is related to the domain orientation in the paper.

**Literature.** None.

**Alternatives.** Composition (Ge vacancies, Ge/Te ratio), grain size, defect density and grain-boundary scattering would each change mobility and possibly spin-orbit conversion; nothing in the paper shows that they do not differ as much as the domain orientation.

**Standard practice.** T-THIN-FILM-GROWTH 4 (P-25): composition measured on the films; growth conditions given (P-24). Both absent.

**Strongest reading.** The films differ in domain orientation (A-04); they also differ in composition and mobility by amounts not analysed. Which difference is "main" is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3 ("different compositions"); Table 1; Fig. 1d
- **Would settle it:** Composition (e.g. EDX/RBS/XPS) and grain-size data for both films, alongside the XRD texture.

### A-06: GeTe2 has "improved crystalline quality"

**Claim (verbatim).** "by using GeTe films of improved crystalline quality" (Abstract)

**Internal evidence.** The only structural evidence distinguishing the films is the absence in GeTe2 of tilted-domain shoulders (A-04). Raman (Fig. 1b) does not distinguish them. The transport data point the other way if read as a quality indicator: GeTe2's Hall mobility is 3.3× lower (Table 1), the paper does not comment. The XRD and Hall data are on films whose thickness and substrate for XRD are not stated, and on 100 nm films on SiO2 for Hall, whereas devices use 10 nm on TiN.

**Literature.** None cited.

**Alternatives.** "Improved crystalline quality" could mean better texture (shown) or fewer defects/larger grains (not shown; the lower mobility does not suggest it).

**Standard practice.** P-28 (texture beyond a symmetric scan; same films as devices), P-25 (composition).

**Strongest reading.** GeTe2 films have a more complete c-axis out-of-plane texture than GeTe1 films.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; Table 1
- **Would settle it:** XRD (with rocking curves) and STEM of the 10 nm device films of both recipes, plus a stated definition of "crystalline quality".

### A-07: Similar carrier density, threefold mobility difference

**Check.** Recomputed ρ = 1/(neµ): GeTe1 1/(3.52×10^20 × 1.602×10^−19 × 74.25) = 2.39×10^−4 Ω cm; GeTe2 1/(3.80×10^20 × 1.602×10^−19 × 22.24) = 7.39×10^−4 Ω cm, matching Table 1. The Fig. 1f slope (about 0.18 Ω/T for GeTe2 over ±0.5 T, t = 100 nm) gives n ≈ 3.5×10^20 cm−3, consistent. The U(I) slopes in Fig. 1e (15 Ω and 4.8 Ω) are in the 3.1 ratio of the resistivities. Mobility ratio 74.25/22.24 = 3.3. Measured on 100 nm reference films, not device films (P-30).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-08: Values consistent with [30]

**Claim (verbatim).** "These values are consistent with those previously reported for epitaxially grown GeTe films [30]." (p. 3)

**Internal evidence.** No values from [30] are quoted.

**Literature.** Only the abstract of [30] was reached (C-005). It describes van der Waals epitaxy of α-GeTe(111) on 200/300 mm wafers by an industrial process, so "epitaxially grown" fits, but the abstract gives no resistivity, carrier density or mobility.

**Alternatives.** Not applicable.

**Standard practice.** A comparison should state the values compared.

**Strongest reading.** Cannot be judged from the material reached.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-005
- **Would settle it:** The transport values in the full text of [30], quoted beside Table 1.

### A-09: R(T) supports metallic transport in GeTe

**Claim (verbatim).** "The temperature dependence of the resistivity further supports metallic-like transport in these GeTe films (see Supplementary material S1)." (p. 3)

**Internal evidence.** S1 reports the sheet resistance of the full TiN/GeTe1/SbTe stack (27.7 → 24.7 Ω/□ from 290 to 15 K) and itself states that this "gives the sheet resistance of the whole stack, dominated by the least resistive layer, and not the resistivity of the GeTe1 alone." With GeTe1 at 2.39×10^−4 Ω cm (Table 1), 10 nm of it would be about 239 Ω/□, so the 27.7 Ω/□ stack is dominated by TiN. The main-text sentence also calls the quantity "resistivity", which S1 says it is not. No R(T) of a GeTe film alone is shown.

**Literature.** None.

**Alternatives.** Metallic TiN alone produces the same R(T).

**Standard practice.** P-30: R(T) of the GeTe film on an insulating substrate.

**Strongest reading.** The stack is metallic; nothing is shown about GeTe alone. (Degenerate p-type GeTe is commonly metallic, so the statement is plausible, but S1 does not support it.)

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: S1, Fig. S1
- **Would settle it:** R(T) of a GeTe1/GeTe2 film on SiO2.

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05, A-06
- Registry changes made in this phase: none
