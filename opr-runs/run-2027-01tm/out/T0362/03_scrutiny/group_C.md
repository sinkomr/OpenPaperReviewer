# Group C: Magnetotransport

### C-01: electron-dominated conduction across the series

**Claim (verbatim).** "Magnetotransport measurements of a series of (Bi1−x Sbx )2 Te3 thin films indicate electron-dominated conduction" (Abstract)

**Internal evidence.** Fig. 2a shows a negative Hall slope for one film (pn thick per the text; the caption says nn). Table II gives magnitudes without signs, and no Hall trace for pp, pn thin or the other 34 nm film is shown. STS calls pp and pn thin p-type (B-02).

**Literature.** The pp row is taken from Liu et al. [C-003], which reports negative low-temperature R_H for 6 and 15 nm Bi0.64Sb1.36Te3, so pp-like films there were electron dominated in Hall.

**Alternatives.** Mixed electron and hole channels can give a negative low-field slope while holes are present.

**Standard practice.** Signed Hall data for every film (P-1).

**Strongest reading.** The film shown in Fig. 2 is electron dominated, and Ref. 26 reports the same for similar thin films.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Table II; C-003
- **Would settle it:** Signed R_H(B) for all four films.
- **Summary:** This paper shows a Hall sign for one film; Ref. 26 covers a pp-like film; two films have none.

### C-02: surface-state carrier concentrations

**Claim (verbatim).** "The low-field Hall data and the zero-field sheet resistance were used to compute surface state carrier concentrations that are consistent with literature reports" (Sec. III, p. 3)

**Internal evidence.** A Hall measurement returns a total (weighted) sheet density of all conducting channels. For pn thick, n = B/(e R_H) = 14 T/(1.6e-19 C x 570 Ohm) = 1.5e17 m^-2 = 1.5e13 cm^-2, reproducing Table II. One Dirac surface holds n = (dE/(hbar v_F))^2/(4 pi). With v_F = 4e5 m/s [C-001] and dE = 0.05 eV this is 2.9e11 cm^-2, or 6e11 for two surfaces, about 25 times below 1.5e13. Holding 7.5e12 per surface needs dE of about 0.26 eV, larger than the measured gaps.

**Literature.** Weyrich et al. [C-002] report sheet densities up to about 3e13 cm^-2 and say this is more than surfaces alone give (about 1e13 per surface for a 150 meV gap). The Table II values are comparable, and 1.5e13 is within two surfaces of that rough ceiling, so that source does not rule out surface carriers. It does not show that these carriers are at the surfaces.

**Alternatives.** Bulk or impurity-band carriers, interface layer (the Sb layer and disordered Al-O-Sb-Te layer of Fig. 5), and two-carrier distortion of the Hall slope. None is excluded.

**Standard practice.** Quantum oscillations, gating or multi-channel analysis (P-17).

**Strongest reading.** The Hall sheet densities are comparable to other reports for this alloy. That they are surface-state concentrations is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table II, Fig. 1d, 1e; C-001; C-002
- **Would settle it:** Gate-dependent Hall or quantum oscillations that count surface carriers.
- **Summary:** The densities are comparable to literature values, but nothing shows that they belong to surface states.

### C-03: transport probes surface states only

**Claim (verbatim).** "It is emphasized that the transport measurements carried out on such samples probe the surface states and not the bulk states." (Sec. III, p. 2)

**Internal evidence.** The claim is made from STS, which is not a transport measurement. Using the numbers of C-02, surface states at the STS Dirac-point positions would hold only a few percent of the Hall density. For pn thick, STS puts the surface Dirac point above E_F (holes) while Hall gives electrons; even with E_DP a whole measured gap (0.215 eV) below E_F, two surfaces hold about 1.1e13 cm^-2, below 1.5e13. This assumes linear dispersion, v_F = 4e5 m/s and room-temperature, top-surface band positions; a gap at its upper error (0.32 eV) would remove the shortfall in that extreme case. Ref. 26 also found electron Hall sign with E_F near the valence edge [C-003], which band bending or the buried surface could explain.

**Literature.** v_F from [C-001].

**Alternatives.** Conduction through film interior, interface layers or defects, which the later part of the paper itself proposes for twins.

**Standard practice.** Thickness scaling, gating, Shubnikov-de Haas (P-7, P-10).

**Strongest reading.** Surface states plausibly contribute to transport in these films, alongside other channels. The exclusive wording, and not the bulk states, is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table II, Fig. 1d, 1e; C-001
- **Would settle it:** A thickness series at fixed composition, or gating, that isolates the surface conductance.
- **Summary:** Surface states may contribute; that transport probes them and not the bulk is not shown.

### C-04: WAL from topological surface states

**Claim (verbatim).** "with weak anti-localization attributed to topological surface states (TSSs)" (Abstract)

**Internal evidence.** The HLN fits are good. Recomputing Eq. (1) with alpha = 0.83 and l_phi = 125 nm gives -0.53 e^2/h at 0.5 T, matching the 0.4 K data, and the 10 K curve also reproduces (l_phi about 66 nm). This paper shows only perpendicular-field data.

**Literature.** Liao et al. [C-005] and Steinberg et al. [C-006] show alpha between 1/2 and 1 for coupled surface and bulk channels, and alpha near 1/2 also in bulk-conducting films. Ref. 26 [C-003], on a similar 6 nm film, found the low-field cusp absent in parallel field, which supports two-dimensional transport but not that the channels are surface states.

**Alternatives.** Bulk or interface-layer carriers with strong spin-orbit coupling also give WAL. No gating or thickness dependence excludes this, and this paper gives no tilted-field data for its 34 nm films.

**Standard practice.** Perpendicular and parallel field comparison (P-6).

**Strongest reading.** The films show weak antilocalization with an effective prefactor of order one channel, consistent with, but not specific to, surface states.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Table II; C-003; C-005; C-006
- **Would settle it:** Tilted-field magnetoresistance scaling with B cos(theta), plus gating.
- **Summary:** A 2D WAL signal is well fitted, but its assignment to surface states is not tested.

### C-05: dephasing exponent and charge puddles

**Claim (verbatim).** "yields p = 0.5, similar to the p value attributed to coupling between TSSs and so-called localized charge puddles associated with defects in thin films" (Sec. III, p. 3)

**Internal evidence.** Table II gives p from 0.42 to 0.60. The line in Fig. 2d follows the data above about 1.5 K only; below 1 K l_phi saturates. pp has three points and pn thin four (Fig. 3). No fit range or uncertainty is given.

**Literature.** Liao et al. [C-005] find p = 0.45 to 0.60 in the decoupled surface regime (alpha near 1) and attribute it to charge puddles. These films have alpha from 0.78 to 1.77.

**Alternatives.** Electron-electron dephasing combined with saturation; coupled-channel effects.

**Standard practice.** Fit range and uncertainty (P-3).

**Strongest reading.** Above about 1 K the exponent resembles one reported for gated (Bi,Sb)2Te3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, Fig. 3; C-005
- **Would settle it:** Fits with stated range and errors for each film.
- **Summary:** Exponent agrees above 1 K; data saturate below, and some films have only three or four points.

### C-06: alpha variation and extra sources

**Claim (verbatim).** "The variation of α observed in (Bi1−x Sbx )2 Te3 films (Table II) suggests the presence of unidentified charge sources beyond the top surface states may be influencing conduction channels." (Sec. III, p. 3-4)

**Internal evidence.** alpha = 0.78 to 1.77 and 1. A value of 1.77 needs at least four independent channels in the simple count. alpha scales directly with the sheet-resistance conversion factor from COMSOL, which is not listed per sample.

**Literature.** Channel counting as in [C-005], [C-006].

**Alternatives.** Error in the geometry factor of irregular hand-soldered contacts.

**Standard practice.** Tabulated conversion factors with uncertainty (P-5).

**Strongest reading.** More than one phase-coherent channel contributes, subject to the geometry calibration.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II, SI I
- **Would settle it:** Patterned Hall bars, or listed factors with uncertainties.
- **Summary:** alpha above 0.5 implies more than one channel; the values also depend on geometry factors not listed.

### C-07: similar l_phi(T)

**Check.** In Fig. 3 the four sets follow a common trend above 1 K within the scatter of the symbols.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** The four data sets overlap closely above 1 K.

### C-08: alpha = 0.5 per channel

**Check.** Liao et al. [C-005] and Steinberg et al. [C-006], read in full, state this counting. Refs. 29, 30, 32 and 33 were not read in full.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-005; C-006
- **Summary:** Standard HLN channel counting, confirmed in two opened sources.

## Group C summary

- Verdicts: 2 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
