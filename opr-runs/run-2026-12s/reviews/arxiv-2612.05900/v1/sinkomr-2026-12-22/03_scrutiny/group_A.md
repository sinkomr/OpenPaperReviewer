# Group A: Material, design and prior work

### A-01: Cited basis for multichannel decoherence

**Claim (verbatim).** "it is especially difficult to determine whether the transition from bulk classical transport to observing mesoscopic transport is fundamentally limited by decoherence processes or by the inability to isolate the coherent channel" (Sec. 1, p. 2-3, refs 1-3)

**Internal evidence.** Asserted by citation; no data bear on it.

**Literature.** The abstracts of refs 1 and 2 describe current and intensity noise correlations and shot noise in phase-coherent multichannel conductors [C-001] [C-002]. Neither abstract mentions the question of separating decoherence from a parasitic channel.

**Alternatives.** None that changes the verdict.

**Standard practice.** Ordinary practice for this kind of statement.

**Strongest reading.** Multichannel mesoscopic transport has a theoretical literature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Would settle it:** A reference that addresses parallel incoherent or parasitic channels in coherence measurements.
- **Summary:** The cited works treat current noise in mesoscopic conductors, not decoherence versus channel isolation.

### A-02: Gamma-L separation in the 12-14 at.% layers

**Claim (verbatim).** "where the Γ valley is located approximately 80–100 meV below the L valley" (Sec. 2, p. 4, ref 5)

**Internal evidence.** No measurement here. If both L and Γ are occupied, the Γ Fermi energy is at least the separation. The Γ density read from the 24.8 T frequency, 7.0e17 cm^-3 (B-03), gives E_F = hbar^2 k_F^2 / 2m = 47 meV for m = 0.061 m0, below 80-100 meV. Nonparabolicity, band-gap renormalization at 3-4e19 cm^-3 doping and depletion can all change this, so it is a flag, not a contradiction.

**Literature.** Ref 5 was not reachable in this run (network policy); only its title and record were confirmed [C-005].

**Alternatives.** None that changes the verdict.

**Standard practice.** A band-structure value should be traceable to the layer's composition and strain (P-10).

**Strongest reading.** Both layers are direct-gap by the cited calculations.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 2, p. 4
- **Would settle it:** The k·p or DFT band line-up for the measured strain, composition and doping, shown in the SI.
- **Summary:** The cited source could not be read; the paper's own SdH density is in some tension with so large a separation.

### A-03: Direct gap of the 8.5 at.% layer

**Claim (verbatim).** "the reduced Γ–L energy separation (~20 meV) lowers the relative Γ-valley occupation" (Sec. 2, p. 5)

**Internal evidence.** The SI table lists composition, thickness and carrier density but no strain or band calculation for 8.5 at.%. The sign of a ~20 meV separation at this composition depends on residual strain.

**Literature.** The sentence cites ref 19, a positron-annihilation study of vacancies [C-019]; it is not a source of a band separation. Ref 18, which the paper says holds the band calculations, was read only as an abstract [C-018].

**Alternatives.** None that changes the verdict.

**Standard practice.** Strain (XRD or RBS) and the band calculation for this layer (P-10).

**Strongest reading.** The 8.5 at.% layer has a smaller Γ-L separation than the 12-14 at.% layers.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: SI Table 1
- **Would settle it:** Measured strain and computed valley energies for the 8.5 at.% layer.
- **Summary:** No calculation, strain value or source for the 20 meV figure is given in this paper.

### A-04: Vacancy acceptors as the Sn-dependent cause

**Claim (verbatim).** "simultaneously reducing the concentration of vacancy-related acceptor defects19, thereby suppressing the residual p-type GeSn buffer conductivity" (Sec. 2, p. 5; repeated Sec. 3.4, p. 12)

**Internal evidence.** SI Table 1 gives buffer hole densities of 6e17 (8.5 at.%), 22e17 (12 at.%) and 11e17 cm^-3 (14 at.%) at 300 K: the 14 at.% buffer has half the acceptors of the 12 at.% one. Fig. SI-2a shows conductivity rising 8.5 < 12 < 14 at.%. Density and conductivity therefore do not follow the same order.

**Literature.** Ref 19 (full text) measured positron lifetimes for 6.5-13.0 at.% Sn: lifetime is inversely proportional to Sn content, divacancies dominate and the vacancy-cluster fraction falls as Sn rises [C-019]. It does not report that acceptor concentration increases with Sn. The paper also cites refs 5 and 6 for this: ref 5 could not be read [C-005]; the preprint of ref 6 does not mention vacancies or acceptors [C-006].

**Alternatives.** Sn-dependent strain relaxation and dislocation-related acceptors, buffer thickness (279-364 nm) and growth temperature could all set the buffer conduction; nothing separates them.

**Standard practice.** A defect-density or hole-density series against Sn that is monotonic, or an identified acceptor (P-9).

**Strongest reading.** The 8.5 at.% buffer has the lowest hole density and lowest measured conductivity of the three. The conclusions use that measurement (F-01), not the vacancy explanation, so the gap calls for a caveat.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Table 1; Fig. SI-2a; C-019; C-006
- **Would settle it:** Temperature-dependent Hall density and mobility of each etched buffer, with defect characterization on the same wafers.
- **Summary:** The cited study reports no rise of acceptor density with Sn, and the paper's own buffer densities do not rise monotonically.

### A-05: Crystal quality from TEM

**Claim (verbatim).** "The high crystalline quality of the layers is confirmed by the high-resolution transmission electron microscopy (HR-TEM) image shown in Fig. 1a." (Sec. 2, p. 4, Fig. 1a)

**Internal evidence.** Fig. 1a has a 1 nm scale bar and covers about 4 nm x 3 nm. It shows an ordered lattice; it cannot show dislocation or defect densities. It is not stated which Sn content it shows.

**Literature.** No outside source is needed beyond the paper.

**Alternatives.** None that changes the verdict.

**Standard practice.** Low-magnification cross-section with defect counting, or XRD rocking curves.

**Strongest reading.** The imaged region is crystalline.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1a
- **Would settle it:** Wide-field TEM or XRD data for each of the three wafers.
- **Summary:** One lattice image a few nanometres wide shows local order, not layer quality.

### A-06: Prior-work transport parameters

**Claim (verbatim).** "effective masses in the range of 0.034-0.061 times the free electron mass (m0), quantum mobilities approaching 2000 cm2 V-1·s-1, and phase-coherence lengths of up to ~150 nm at 2 K" (Sec. 3, p. 6-7, ref 18)

**Internal evidence.** Imported values; they serve as the baseline for B-04 and B-08.

**Literature.** Ref 18's abstract confirms SdH-derived Γ effective mass and mobility and WL coherence lengths in Hall bars up to 14 at.% Sn, without numbers [C-018].

**Alternatives.** None that changes the verdict.

**Standard practice.** Ordinary practice for this kind of statement.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-018
- **Would settle it:** The values quoted with their table or figure in ref 18.
- **Summary:** The cited paper was available only as an abstract, which gives none of these values.

## Group A summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
