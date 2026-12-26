# Phase 3, Group D: Cross-edge interpretation

Passages re-read: pp. 9, 11; Fig. 1c (cropped at 300 dpi), Figs. 2b, 2c, 2e, 3a–3e; SI pp. 18–20.

Fig. 1c, read for this group (±0.05 eV):
- VBM at Γ ≈ −0.72 eV, CBM at T ≈ +0.45 eV.
- The top valence band is light red/white (mixed, Se-weighted) at Γ and blue (Re) along Z–T–Y–V–U.
- Strongly Se-weighted (red) states also lie deeper, at ≈ −1.2 eV (Γ), ≈ −1.7 eV (V–U) and ≈ −2.0 eV (Z, T), i.e. 0.5–1.3 eV below the VBM, inside the hole manifold the pump fills.
- The lowest conduction band spans ≈ 0.45 → 0.65 eV, or ≈ 0.45 → 0.85–0.95 eV if it is followed through the crossing between P and Γ (width ≈ 0.25–0.5 eV; re-read in Phase 7); the top valence band spans ≈ −0.72 → −1.1 eV (≈ 0.35–0.4 eV).
- A flat group of Re bands sits at ≈ 1.3 eV.

### D-01: Electrons on both Re and Se

**Check.** Electron (negative) features appear at both edges (≈ 47.8 eV Re, Fig. 2a; ≈ 58.1 and 59.3 eV Se, Fig. 3a). The CBs are Re-dominated but have Se weight visible in Fig. 3e. The statement is a qualitative reading of both edges.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Electron-blocking features are seen at both edges.

### D-02: Hot holes predominantly on Re; 0.6 eV higher Re cutoff

**Claim (verbatim).** "This observation is consistent with our experimental findings that hot holes occur predominantly at the Re sites after photoexcitation and our BSE theory that requires 0.6 eV higher hole cutoff energies on Re sites than Se sites to agree with experiment." (p. 9)

**Internal evidence.**
- Eh is a band-energy cutoff (Eq. S1): every VB state between the VBM and Eh is emptied, whatever its atomic character.
- Each band state has fixed Re and Se projections, already used by the BSE at each edge. Fits with Eh = 3.1 eV at Re and 2.5 eV at Se at the same delay (0.07 ps) therefore describe two incompatible hole distributions, not a site-resolved population (cf. C-06).
- The deep states the Re fit empties (1.3–1.9 eV below the VBM) include strongly Se-weighted ones (Fig. 1c, header).
- The later-time comparison pairs different delays (1.7 against 2.3 ps), and the Re value is given as both 2.0 and 1.5 eV (B-08).
- The paper's own wording conflicts: hole states have Re character "particularly near the top of the valence bands" (p. 9), then the VB top at Γ "has increasing contributions from Se atoms". Fig. 1c supports the latter.

**Literature.** None; model logic (P-27).

**Alternatives.** The coarse cutoff grid (0.5–0.6 eV steps), model error at one edge (A-10), or a non-cutoff distribution.

**Standard practice.** One distribution fitted to both edges, with uncertainties.

**Strongest reading.** Fitted separately, the Re edge prefers a deeper hole cutoff than the Se edge at 0.07 ps. That is a property of the fits.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 9; paper: Eq. S1, SI p. 19; paper: Fig. 1c; paper: Figs. 2b, 3b
- **Would settle it:** A joint two-edge fit with one Eh per delay, plus the Re/Se-projected hole density against energy from the DFT.
- **Summary:** Different per-edge cutoffs at one delay imply inconsistent hole distributions, not holes localized on Re; Se-rich states also lie deep.

### D-03: Spectral crossing at 57–58 eV

**Check.** Fig. 3a shows the ≈ 57–58 eV region negative at early delays and positive after ≈ 1 ps. Fig. 3b, 3d (yellow) show the same. The sign change is an observation and is supported. The phrase "transferred to holes" is interpretation, judged in D-04. The region contains two overlapping features, 3d3/2 → VB at 57.5 and 3d5/2 → CB at 58.1 eV (C-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The negative-to-positive sign change at 57–58 eV is visible in Fig. 3a and 3b.

### D-04: Hot-hole transfer from Re to Se

**Claim (verbatim).** "The net effect of hot hole thermalization is equivalent to hot hole transfer from Re to Se atoms in the unit cell." (p. 9; abstract: "identify hot hole transfer from Re to Se atoms")

**Internal evidence.**
1. The evidence is hole cooling at both edges on ≈ 1 ps (B-06, C-04), comparable time constants (Figs. 2d, 3d), the Se crossing (D-03), and Fig. 1c, where the VBM at Γ is more Se-weighted than the band along Z–U.
2. The Se crossing is what hole cooling in energy alone produces. In the paper's own BSE (Fig. 3c top), lowering Eh moves the Se hole absorption from ≈ 55.4 to ≈ 56.7 and 57.5 eV, and the total Se hole signal gets smaller (Eh = 1.5 eV is the weakest curve), not larger. So the model reproduces the crossing through cooling in energy alone. Any gain in Se share that comes with it is the change in orbital character that cooling toward the VBM implies, not a separate transfer, and it is not quantified.
3. A transfer would mean the Se-projected hole population grows relative to the Re-projected one. That would need integrated or projected hole weights at the two edges against delay, which are not shown. The DFT Se weight against energy is not quantified either (Fig. 1c is a colour map).
4. Se-weighted states also lie deep in the hole manifold (header).
5. The two edges need inconsistent cutoffs (C-06, D-02), which weakens any cross-edge comparison.
6. The paper's own wording, "equivalent to", concedes that the transfer is a re-description of cooling.

**Literature.** DFT at the experimental lattice gives the VBM at Γ [C-003], consistent with Fig. 1c. No opened source tests a site transfer.

**Alternatives.**
- Pure cooling in energy, with the Se crossing produced by the 3d3/2 replica of the up-shifting hole feature plus decay of the overlapping 58.1 eV bleach.
- Lattice heating (group B calculation) and dispersive reflectivity.

None is excluded (P-8).

**Standard practice.** Projected hole populations, as above; a joint fit (P-27).

**Strongest reading.** Holes cool toward the VBM within ≈ 1 ps at both edges. Because, in the DFT, the VBM at Γ carries more Se weight than the Re-dominated band below it, the average hole state plausibly gains Se character as it cools. The data do not measure that change in character separately from cooling.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c (top), Fig. 3a, 3d; paper: Fig. 1c; paper: p. 9
- **Would settle it:** Re- and Se-projected hole populations against delay, from a joint BSE fit of both edges, compared with the DFT projected DOS against energy.
- **Summary:** Hole cooling toward a more Se-weighted VBM is shown; a Re→Se transfer beyond cooling in energy is not, and the model reproduces the Se crossing without it.

### D-05: Re→Se transfer slows hole diffusion at Se sites

**Claim (verbatim).** "this suggests that the hole transfer from Re to Se atoms slows down overall hole diffusion at Se sites, which leads to the observed spectral crossing at the Se edge." (p. 9)

**Internal evidence.** No spatial or diffusion measurement is made, and the "hole diffusion at Se sites" is not defined. The only argument is that the Se crossing and Re cooling times are comparable. The crossing is already accounted for by cooling in energy (D-04).

**Literature.** None cited.

**Alternatives.** Cooling in energy alone (D-04).

**Standard practice.** A diffusion claim needs spatially resolved or density-dependent measurement. A statement this vague is untestable as written. It would become testable as a predicted relation between a hole diffusion coefficient and the crossing time.

**Strongest reading.** The crossing time is comparable to the Re cooling time.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: p. 9
- **Would settle it:** A definition of the diffusion meant, and a measurement (spatial or density-dependent) that it predicts.
- **Summary:** No diffusion is measured; the crossing is already explained by hole cooling.

### D-06: "Ultrafast Hole Transport" (title)

**Claim (verbatim).** "Ultrafast Hole Transport and Electron Localization in Superatomic Re6Se8Cl2" (title)

**Internal evidence.** "Transport" usually means motion of carriers through the crystal. The paper measures energy relaxation of holes and infers a change in orbital character within the unit cell (D-04). It makes no measurement of displacement, mobility or diffusion (D-05). The conclusion speaks of "real-space charge transfer processes" (p. 11), resting on D-04.

**Literature.** Transport in this material has been measured by direct imaging [C-004]; no such measurement is made here.

**Alternatives.** As D-04.

**Standard practice.** A transport claim needs spatial, temporal or conductivity evidence (P-14).

**Strongest reading.** Ultrafast (≈ 1 ps) hole cooling, with a plausible shift of hole character toward Se.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: title; paper: pp. 9, 11
- **Would settle it:** A spatially or conductivity-resolved hole measurement, or retitling to "hole thermalization".
- **Summary:** The paper shows ultrafast hole cooling, not transport; "transport" outruns the evidence.

### D-07: Flat conduction bands inferred

**Claim (verbatim).** "By correlating spectral features at the Re and Se edges, we infer the existence of flat conduction bands" (abstract)

**Internal evidence.**
- The inference rests on B-07 and C-05: no resolved electron cooling. Those are ambiguous on their own (cooling within ~0.1 ps cannot be excluded; the Se bleach falls 40 % with a "thermalization time constant" of 0.8 ps) and mutually inconsistent (C-06: Ee = 2.0 eV against 3.1 eV).
- Unresolved electron cooling is not specific to flat bands. It would also follow from fast cooling, probe insensitivity, or a phonon bottleneck between separated CB manifolds; Fig. 1c shows a gap between the lowest CB group (≤ 0.95 eV) and the flat group at ≈ 1.3 eV.
- In Fig. 1c the lowest CB is not much flatter than the top VB: its width is ≈ 0.25–0.5 eV, depending on how band crossings are followed, against ≈ 0.35–0.4 eV.
- The "correlation" of the two edges is what gives the inconsistent cutoffs.

**Literature.** DFT already finds "a congested band structure with relatively flat bands" and heavier electrons than holes (m*e = 1.26, m*h = 0.61 m0) [C-003]. Quasi-flat bands are also proposed in [C-004]. Relatively flat CBs are therefore established by DFT, not newly inferred.

**Alternatives.** Listed above; none tested (P-8).

**Standard practice.** An independent band-structure measurement (ARPES or effective-mass transport) or a quantitative link between electron cooling rate and CB dispersion (P-13).

**Strongest reading.** The XUV data are compatible with the relatively flat, heavy-electron CBs predicted by DFT. They do not independently establish them.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-06
- **Basis:** paper: Fig. 1c; paper: Figs. 2b, 3b, 3d; C-003
- **Would settle it:** A model linking electron cooling time to CB dispersion, tested against a joint two-edge fit, with delays inside the rise.
- **Summary:** Consistent with DFT's relatively flat CBs, but the XUV evidence is ambiguous, mutually inconsistent across edges, and not specific to flatness.

### D-08: VBs much more dispersive; electron localization

**Claim (verbatim).** "Our consensus is that the electrons experience very little relative thermalization in energy compared to holes in the Re6Se8Cl2 superatomic crystal, suggesting that the VBs are much more dispersive, with more delocalized electronic states than the CBs." (p. 11; title: "Electron Localization")

**Internal evidence.**
- The relative thermalization rests on B-07 and C-05 (above).
- The paper's own band structure (Fig. 1c) shows comparable widths for the band-edge VB and CB (≈ 0.35–0.4 against ≈ 0.25–0.5 eV), not "much more dispersive" VBs.
- No measurement of localization is made: no mobility, polaron signature or spatial extent.

**Literature.**
- At the band edges, DFT gives a hole mass about half the electron mass [C-003]. That supports a modest version: holes lighter than electrons.
- Room-temperature exciton-polaron propagation in this material is quasi-ballistic over microns [C-004]. That is at far lower density, and for excitons, but it sits uneasily with "electron localization" as a property of the crystal.

**Alternatives.** As D-07.

**Standard practice.** A localization claim needs a localization measurement (P-13, P-14).

**Strongest reading.** Holes are lighter than electrons at the band edges (DFT), and electron cooling is not resolved in these spectra. "Much more dispersive" and "localization" are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-07
- **Basis:** paper: Fig. 1c; paper: p. 11; C-003
- **Would settle it:** Band-edge effective masses or bandwidths from the paper's own DFT, and a direct probe of electron localization (e.g., THz mobility at this density).
- **Summary:** DFT gives holes ~2× lighter than electrons, but the paper's own bands show comparable edge widths, and no localization is measured.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04 (E-06, F-01), D-07 (F-05)
- Registry changes made in this phase: none
