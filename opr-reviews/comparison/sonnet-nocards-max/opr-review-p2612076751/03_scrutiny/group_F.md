# Phase 3: Group F, calculations

Figures re-read for this group: Fig. 6(a)-(d), Fig. 7(a)-(d), Fig. 8, Fig. S6, Fig. S7, Sec. II.B, Sec. IV. References: [62] opened (arXiv version); [16] could not be opened beyond the bibliographic record. The paper gives no lattice parameter (experimental or optimized), no treatment of the Dy 4f states in the non-magnetic run and no calculated Fermi surface or conductivity.

### F-01: calculations reveal a narrow-gap semiconductor

**Claim (verbatim).** "The results of ab-initio electronic band structure calculations revealed that the compound is a narrow-gap semiconductor" (Abstract; Sec. IV, p. 8; Fig. 6(a), (b); Fig. S7)

**Internal evidence.** MBJGGA for the non-magnetic phase at the optimized lattice gives a 27 meV gap with trivial band order (Fig. 6(a)). GGA gives a zero gap with inverted bands (Fig. S7(a)). A lattice parameter smaller by 1% opens the MBJGGA gap to 0.25 eV, about 0.22 eV per 1% (Fig. 6(b)). The ferromagnetic MBJGGA+U calculation gives a 15 meV gap with partly preserved inversion (Fig. 6(c)). The calculated lattice parameter is not stated and no experimental one is given (no diffraction), so which of these structures corresponds to the crystal is unknown. The antiferromagnetic ground state is not calculated, and the treatment of the Dy 4f states in the non-magnetic run is not stated. The measured transport shows electrons and holes of order 10^18 cm^-3 at 2 K, which a 27 meV gap does not provide without in-gap states or band overlap (E-08).

**Literature.** [62] (C-010) confirms the strong dependence of the band structure of half-Heuslers on the exchange-correlation potential and says it "calls for more detailed experimental works". [16] (C-014) could not be opened.

**Alternatives.** A different functional, lattice parameter, U or 4f treatment gives a zero gap (GGA), an inverted structure or a gap of 0.25 eV, as the paper's own variants show. Nothing in the paper chooses among them by experiment.

**Standard practice.** State the lattice parameter against experiment, the 4f treatment and the sensitivity of the gap (P-2, P-29).

**Strongest reading.** The MBJGGA calculation for the non-magnetic phase at the optimized lattice gives a 27 meV gap with trivial order; other settings in the same paper give zero gap or inversion, so the gap is a calculation-dependent number and not a revealed property of the compound.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a)-(c), Fig. S7(a); C-010
- **Would settle it:** The experimental lattice parameter with the calculation repeated at that parameter, and an experimental gap or activation energy.

### F-02: trivial band order, similar to LuPtSb

**Claim (verbatim).** "A topologically trivial band order is predicted (the s-type Γ6 states are located above the p-type Γ8 bands), similarly to the recent findings for LuPtSb [16]." (Sec. IV, p. 8)

**Internal evidence.** Fig. 6(a) shows the s-type (red) Gamma-6 states above the p-type (blue) Gamma-8 states in the non-magnetic MBJGGA run, so the band-order statement holds for that run. The same paper finds partial inversion in the ferromagnetic run and inversion in GGA (F-01, F-07).

**Literature.** [16] (C-014) could not be opened, so the parallel with LuPtSb is unchecked. [62] (C-010), which was opened, lists LuPtSb among nine compounds identified as topological candidates under MBJLDA, which points the other way for the lutetium analogue; the two may differ in setup.

**Alternatives.** Different lattice parameters or functionals between [16] and this work would account for a difference.

**Standard practice.** A parallel with a published calculation is made with the same functional and lattice parameter (P-29).

**Strongest reading.** The paper's own MBJGGA run for the non-magnetic phase has trivial order; the parallel with [16] is unverified and [62] gives a reason for caution.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** The LuPtSb band order in [16] with its functional and lattice parameter.

### F-03: anisotropy of valence bands and sensitivity to magnetic polarization

**Claim (verbatim).** "showing pronounced anisotropy of valence bands and strong sensitivity to magnetic polarization" (Abstract; Sec. IV, pp. 8-9; Figs. 6(c), (d), 7, 8)

**Internal evidence.** Non-magnetic MBJGGA gives a 27 meV gap with trivial order, the ferromagnetic MBJGGA+U run a 15 meV gap with partly inverted bands (Fig. 6(a) against (c)). Fig. 7 shows the valence-band maximum and the Fermi-level position changing by tens of meV (inside a 0.3 eV window) between magnetization along [001], [011] and [111], and the splitting of the valence bands near Gamma. These are statements about the calculated fully polarized ferromagnetic state with U_eff = 8 eV, which is not the measured state (antiferromagnetic below 2.2 K, paramagnetic or field-polarized above). The non-magnetic and ferromagnetic runs may also differ in the 4f treatment (not stated), so part of the change may not come from polarization.

**Literature.** None cited for this result.

**Alternatives.** The dependence on magnetization direction is the expected spin-orbit effect of a polarized 4f moment; the strength of the effect depends on U_eff and the lattice parameter, which are not varied for this result.

**Standard practice.** State the 4f treatment of each run and show sensitivity to U_eff (P-2, P-29).

**Strongest reading.** As a statement about the calculations: the computed band structure of the ferromagnetic phase differs from the non-magnetic one and depends on the magnetization direction by tens of meV near Gamma.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-04: band anisotropy "can account for" the transport anisotropy

**Claim (verbatim).** "A comparison of the valence-band structure for the [001], [011], and [111] directions [Figs. 7(b)-(d)] reveals a strong anisotropy of the electronic bands, which can account for the observed transport anisotropy." (Sec. IV, p. 9; Fig. 7)

**Internal evidence.** This claim is graded on the link to the measured anisotropy; the descriptive half (the bands are anisotropic) is graded under F-03. Fig. 7(b)-(d) show the calculated bands for three magnetization directions, which supports the anisotropy statement (F-03). No Fermi surface, carrier velocity or conductivity is calculated for any direction, and the measured angular magnetoresistance contains a two-fold component that is not allowed by cubic symmetry for the stated geometry (D-02). The calculated state is ferromagnetic, the measured one paramagnetic or field-polarized, and the measured anisotropy depends on field direction and strength, which the calculation does not follow. The paper says the Fermi-surface evolution "is beyond the scope".

**Literature.** None cited.

**Alternatives.** Misalignment, current geometry or magnetic anisotropy of the Dy moments would give an anisotropic magnetoresistance without any change of the bands.

**Standard practice.** Connecting a calculation to a measured anisotropy means calculating the anisotropic quantity (conductivity or magnetoresistance, or at least the Fermi surface) (P-7, P-30).

**Strongest reading.** The calculated ferromagnetic bands depend on the magnetization direction; that this accounts for the measured angular magnetoresistance is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Would settle it:** A calculated Fermi surface and magnetoresistance tensor for the three field directions at the measured carrier density.

### F-05: calculated DOS consistent with the optical conductivity

**Claim (verbatim).** "The overall DOS obtained from the calculations is consistent with the optical conductivity measurements." (Sec. IV, p. 9; Fig. 8, Fig. 4(b))

**Internal evidence.** Fig. 8 shows a gap-like DOS minimum at E_F for the ferromagnetic phase, a broad structure 1.5 to 5 eV below E_F and Dy 4f states above the conduction band minimum. The comparison is qualitative: no joint DOS or sigma_1 is calculated, and a low DOS at E_F neither explains nor excludes the measured Drude weight (omega_p = 180 meV) or the absence of a linear sigma_1 (a cone also has low DOS). The calculated phase is ferromagnetic, the measured one paramagnetic.

**Literature.** [46] (C-001) computes the interband conductivity from the band structure to interpret its spectra, which is the step missing here.

**Alternatives.** Many band structures with a low DOS near E_F would be called consistent.

**Standard practice.** Compare calculated and measured sigma_1 (P-30).

**Strongest reading.** Nothing in the calculated DOS contradicts the measured spectra; the agreement is qualitative.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** A calculated interband sigma_1 compared with the measured spectrum.

### F-06: 2.4 eV band as the energy gap

**Claim (verbatim).** "a broad absorption band centered at around 2.4 eV, which serves as an estimate for the energy gap Egap" (Fig. S6 caption, p. 16)

**Internal evidence.** The paper's calculated gap is 27 meV (non-magnetic, MBJGGA) or 15 meV (ferromagnetic) (Sec. IV), and the main text describes sigma_1 as low and flat up to about 2000 cm^-1 (0.25 eV). In the Fig. S6 inset the red arrow of about 2.5 eV runs from a DOS peak below E_F to a DOS peak above it, i.e. a transition between peaks, not across the gap. The band at 2.4 eV is a high-energy interband feature (the onset of absorption in Fig. S6 lies near 0.3 to 0.4 eV).

**Literature.** None needed.

**Alternatives.** None that make 2.4 eV the fundamental gap given the paper's own numbers.

**Standard practice.** Label spectral features consistently between text and supplement (P-15, P-17).

**Strongest reading.** The 2.4 eV band is a strong interband transition; it is not the energy gap.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S6 caption and inset, Sec. IV (27 meV)

### F-07: close to the boundary between trivial and inverted structures

**Claim (verbatim).** "Rather than identifying DyPtSb as a topological semimetal, the present results suggest that it lies close to the boundary between trivial and inverted electronic structures" (Sec. V, p. 10; Sec. IV, pp. 8-9)

**Internal evidence.** The paper's own runs straddle the boundary: MBJGGA non-magnetic is trivial, GGA is inverted, the ferromagnetic MBJGGA+U run is partly inverted with a 15 meV gap, and a 1% smaller lattice gives a trivial order in GGA (Figs. 6, S7). A statement about these calculations holds. The experiments (optics, transport) do not probe band inversion, so "present results" means the calculations.

**Literature.** [62] (C-010) confirms the strong functional dependence of the band order. [16] (C-014) unopened.

**Alternatives.** A functional-dependent outcome also fits a compound that is clearly trivial or clearly inverted in reality; the calculations cannot decide.

**Standard practice.** A boundary claim is hedged and tied to a tunable parameter (here lattice and functional); the paper does both.

**Strongest reading.** The calculations place DyPtSb near the trivial-inverted boundary and the outcome depends on functional, magnetization and lattice; the real compound's side is not determined, which the hedged wording ("suggest") allows.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group F summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01 (E-08, F-02, F-03, F-07), F-03 (F-04, G-04)
- Registry changes made in this phase: none
