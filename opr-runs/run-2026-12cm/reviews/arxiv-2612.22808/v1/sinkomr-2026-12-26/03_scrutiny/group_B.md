# Group B: WS2/MoS2 spectrum and assignments

### B-01: Multiple dI/dV features

**Claim (verbatim).** "Using vertical Au/hBN/graphene tunnel junctions, we resolve multiple features in the differential conductance of TMD bilayers." (abstract)

**Internal evidence.** Fig. 2a shows clear maxima near −2.25, −1.62 and +1.93 V and a shoulder near −2.0 V. Fig. 3 reproduces these across temperature in the same junction. Fig. 4 shows positive-bias features in four further systems.

**Standard practice.** One junction per system is shown and the smoothing is not described here (P-19, P-8); this does not affect the existence of the large features.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: abstract
- **Summary:** Clear peaks and shoulders are visible in the WS2/MoS2 spectra and at least two features in each other system.

### B-02: First pronounced resonance at +1.22 V

**Claim (verbatim).** "On the positive-bias side, the first pronounced resonance appears at approximately +1.22 V and can be assigned to the first Γ-derived valence-band state (ΓV1 )." (p. 4; also "two prominent positive-bias resonances" (abstract))

**Internal evidence.** Values read from the native figure raster: dI/dV = 0.36, 0.62, 0.88, 0.93, 1.10, 1.31, 1.92, 2.15 (×10⁻⁶ S) at 0.80, 1.00, 1.20, 1.32, 1.48, 1.60, 1.80, 1.92 V (reading ±0.05). There is no local maximum before 1.92 V. The only structure is a reduced slope between about 1.2 and 1.35 V, a few per cent of the height of the 1.93 V peak. The 5 K curve of Fig. 3 looks the same, and its ΓV1 guide crosses a smooth rise. Conductance is already 0.6×10⁻⁶ S at 1.0 V, below the first assigned state, which is not discussed.

**Alternatives.** A smooth tunneling background or smoothing artefact can produce a slope change; no second derivative, fit or second device is shown to exclude this.

**Standard practice.** A shoulder is normally located by a fit with background or a second derivative, with an uncertainty (P-3, P-10).

**Strongest reading.** There is one pronounced positive-bias resonance at about +1.93 V and a weak shoulder near +1.2 to +1.3 V.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a; Fig. 3
- **Would settle it:** d²I/dV² of the raw data from several sweeps and a second device, or a peak fit with stated background.
- **Summary:** Fig. 2a has no peak at +1.22 V: conductance rises monotonically to 1.92 V, with only a faint flattening near 1.24-1.32 V.

### B-03: Prominent resonances are hybridized Gamma states

**Claim (verbatim).** "In particular, the two prominent positive-bias resonances are consistent with interlayer hybridized valence states near Γ." (abstract; p. 8)

**Internal evidence.** DFT Γ valence states sit at 0 and about −0.68 eV (Fig. 2b); markers at 1.22 and 1.93 V differ by 0.71 V. The lower state is drawn as largely MoS2-like, so its hybridization is partial. The lower position of the pair rests on the weak shoulder of B-02. Correcting for graphene's quantum capacitance (B-07) gives about 0.63 eV.

**Literature.** [C-004] (abstract only) reports STS of WS2/MoS2 on graphene; the review could not check the numbers. Exciton-assisted peaks in this geometry occur at 2.05-2.1 V for monolayer WS2 and MoS2 [C-001].

**Alternatives.** ΓV2: exciton-assisted tunneling (the EL of this junction gives excitons at 1.88 and 2.00 eV, Fig. 5d). ΓV1: background curvature. Neither is excluded.

**Standard practice.** Peak position agreement alone does not identify momentum; a rigid offset is free and two positions give one testable separation (P-12, P-23).

**Strongest reading.** The positions are compatible with the DFT Γ splitting.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a,b, 5d; C-001
- **Would settle it:** The same measurement on WS2 and MoS2 monolayer reference junctions: a hybridized pair should be absent in each.
- **Summary:** A 0.71 V separation agrees with the DFT Γ splitting of 0.68 eV, but one feature is only a weak shoulder and the other has an untested exciton explanation.

### B-04: Weak KV and MV features

**Claim (verbatim).** "The second feature near +1.32 V is tentatively assigned to the K-valley valence-band maximum (Kv)" (p. 4; Fig. 2a)

**Internal evidence.** The curve from 1.2 to 1.5 V has a single faint flattening, so two states (ΓV1, KV) are not resolved. The KV dashed line reads 1.38 V in Fig. 2a and 1.36 V in Fig. 3, not 1.32 V. The paper calls the assignment tentative.

**Strongest reading.** Structure near 1.2-1.35 V might contain a K contribution.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a; Fig. 3
- **Would settle it:** A second derivative that separates two features, reproducibly.
- **Summary:** No separate feature is visible at +1.32 V, and the figure places the KV marker near 1.36-1.39 V.

### B-05: QC and KC at the negative-bias onset

**Claim (verbatim).** "The shoulder near −1.54 V is tentatively assigned to KC because it lies close to the QC feature." (p. 4)

**Internal evidence.** The −1.62 V maximum and the steep onset near −1.5 V are clear in Figs. 2a and 3. DFT puts KC 0.11 eV below QC; the markers differ by 0.08 V. The paper calls KC tentative.

**Standard practice.** The K-state tunneling weight is small in STS on TMDs [C-002], consistent with a weak KC.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a,b; C-002
- **Summary:** A clear −1.62 V peak with a flank near −1.54 V fits the DFT order of K below Q, as a tentative assignment.

### B-06: Assignment of −1.98 and −2.26 V

**Claim (verbatim).** "We assign the conductance features at approximately −1.62 V, −1.98 V, and −2.26 V to states near QC , M/2C , and ΓC , respectively." (p. 4)

**Internal evidence.** In Fig. 2c the conduction-band Γ DOS rises from about 2.05 to 2.4 eV with no maximum at 2.26 eV. Q spikes at about 1.9-2.0 eV and an M spike near 1.72 eV are far stronger. The valley DOS is computed for Γ, M, K, Q only (Methods), not M/2. Relative to KC, measured −2.26 V is 0.72 V higher; the ΓC band point is 1.10 eV higher, the Q spikes about 0.75-0.85 eV higher. An M spike near 2.2 eV also lies close to the ΓC energy. M/2 to ΓC is 0.28 V measured against 0.665 eV calculated (p. 4).

**Alternatives.** Q- or M-derived DOS; an overlap with QC2 (the paper suggests this, B-11); exciton-assisted tunneling (−1.98 V against the 2.00 eV WS2 exciton).

**Standard practice.** Momentum assignment normally uses a second observable such as decay length or twist dependence [C-002] (P-23).

**Strongest reading.** Two negative-bias features exist at about −2.0 and −2.26 V; their momentum character is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c; Methods p. 10; C-002
- **Would settle it:** A transport simulation with momentum-dependent barrier decay compared with the whole spectrum, or twist- or thickness-dependent measurements.
- **Summary:** The calculated Γ DOS has no maximum at ΓC, no DOS is computed at M/2, and other calculated peaks fit the −2.26 V maximum at least as well.

### B-07: Sequence and spacing support assignments

**Claim (verbatim).** "For WS2 /MoS2 , comparison of the sequence and relative spacing of the measured features with the valley-resolved density of states calculated by density functional theory supports assignments to electronic states near Γ, K, M, and Q." (abstract)

**Internal evidence.** Recomputed: positive side, KV, ΓV2, MV minus ΓV1 = 0.16, 0.71, 1.32 V (markers) against 0.11, 0.68, 1.28 eV. Negative side, QC, M/2, ΓC minus KC = 0.08, 0.43, 0.72 V against 0.11, 0.41, 1.10 eV. The comparison treats bias as energy. The graphene Fermi level shifts with bias: with ΔEF = (E0/2)(√(1+4eV/E0)−1), E0 = ε(ħvF)²/(4e²d) = 0.081 eV for ε = 3.76, d = 3.5 nm [C-001], bias separations shrink by about 10 % (0.71 V to 0.63 eV; 0.72 V to 0.65 eV).

**Alternatives.** Eight labels are placed against a DOS with many peaks and a free offset for each polarity; several calculated peaks (M at 1.72 eV, Q at 1.9-2.0 eV) have no stated partner.

**Standard practice.** Quantify the match with uncertainties and compare against alternative labellings (P-3, P-23).

**Strongest reading.** The overall order of the clear features is compatible with DFT on the positive side and near the conduction onset.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; p. 4; C-001
- **Would settle it:** A simulated dI/dV (barrier, graphene and momentum matching included) fitted to the measured curve.
- **Summary:** Positive-side spacings and the lowest negative features agree with DFT; the ΓC spacing misses by about 0.4 eV and several assigned features are barely resolved.

### B-08: DFT hybridization at Gamma, not K

**Claim (verbatim).** "This coupling is remarkably strong at the Γ point, whereas it remains virtually negligible at the K points as highlighted in the DFT-calculated hybridized band structure" (p. 4; Fig. 2b)

**Internal evidence.** Fig. 2b layer colouring shows this; the upper Γ valence state is mixed, the lower one is mostly MoS2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4
- **Summary:** Fig. 2b shows mixed-layer colour and splitting at Γ and nearly pure-layer K states, as expected for TMD bilayers.

### B-09: Agreement with published STS

**Claim (verbatim).** "This interpretation is consistent with the scanning tunneling spectroscopy results reported for WS2 /MoS2 by Pielić et al. [28]." (p. 4)

**Internal evidence.** No numbers from [28] are quoted in the paper.

**Literature.** [28] could not be opened in full (publisher 403; no arXiv or repository copy found) [C-004].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-004
- **Would settle it:** The values from [28] tabulated beside the present ones.
- **Summary:** Only the abstract of the cited work could be read, and it gives no values to compare.

### B-10: Features do not coincide with excitons

**Claim (verbatim).** "the observed features do not directly coincide with the respective exciton energies" (p. 3)

**Internal evidence.** The sentence follows the two 5 K MoSe2/WSe2 peaks of Fig. 1b (P1 about 1.33 V, P2 about 1.92 V) and announces more systems; it cites [25] for the contrasting behaviour of monolayers. P1, and the +1.22 to +1.32 V features elsewhere, lie below the A excitons. P2 does not: the paper's MoSe2-only junction peaks at 1.89 V (p. 6). In WS2/MoS2 the 1.93 V peak lies 0.05 and 0.07 V from the excitons this junction emits (1.88 and 2.00 eV, Fig. 5d), against a peak width of roughly 0.5 V above the local background (visual estimate). Figure S12 was not available.

**Literature.** [C-001]: monolayers in this geometry show peaks at 2.05 V (WS2), 2.1 V (MoS2), 1.9 V (MoSe2) and 1.7 V (WSe2), attributed to exciton-assisted tunneling, partly into higher-order or momentum-indirect excitons.

**Alternatives.** Exciton-assisted inelastic tunneling for ΓV2 and for the upper peak of the MoSe2-based bilayers.

**Standard practice.** Exclude inelastic channels by measurement (P-22).

**Strongest reading.** The selenide peaks sit well away from the lowest A excitons, and no WS2/MoS2 peak falls exactly on one; the lower positive-bias features do not coincide with exciton energies. The upper peaks are not shown to be separate from exciton-assisted resonances.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, Fig. 2a, Fig. 5d, p. 6; C-001
- **Would settle it:** Temperature and dielectric-environment dependence of the upper peaks compared with photoluminescence excitons; monolayer reference junctions.
- **Summary:** It holds for the lower positive-bias features, not demonstrably for the upper ones: near 1.92-1.98 V they sit close to monolayer exciton-assisted resonances or the junction's own excitons.

### B-11: QC2 explains small spacing

**Claim (verbatim).** "This could partly account for the smaller measured spacing of 0.28 V compared with the calculated separation of 0.665 eV (Table S2)." (p. 4)

**Internal evidence.** No QC2 feature is resolved; the paper words this as "could". The graphene correction widens rather than closes the gap (B-07).

**Strongest reading.** Overlap of unresolved states is one possible cause.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** A broadened-DOS simulation showing the apparent shift.
- **Summary:** An unresolved contribution is proposed to move a peak, without a fit or simulation.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-06, B-07, B-10
- Registry changes made in this phase: none
