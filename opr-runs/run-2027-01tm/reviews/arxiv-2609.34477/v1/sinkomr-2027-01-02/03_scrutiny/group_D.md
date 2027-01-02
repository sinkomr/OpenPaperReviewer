# Phase 3: Group D, Magnetotransport and topology

### D-01: Negative LMR observed

**Claim (verbatim).** "the observations of negative longitudinal magnetoresistance" (Abstract; Sec. 3.3, Fig. 6(a))

**Internal evidence.** Fig. 6(a): about −40 % at 7 and 10 K, −32 % at 15 K, −11 % at 30 K, 14 T; positive at high field at 3 K. Fig. 6(b): about −2.5 % at 50 K.

**Literature.** Current jetting can produce apparent negative LMR when transverse MR is large [C-002]; contact geometry is not given.

**Alternatives.** Jetting could contribute at low temperature; the large negative MR near TC, where spin scattering is strong, is expected anyway.

**Standard practice.** Contact geometry and multiple voltage pairs (P-10); optional for the bare observation.

**Strongest reading.** A negative longitudinal signal is observed; its meaning is judged in D-04 and D-13.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6(a)-(c)
- **Summary:** A negative MR for B∥I∥c is measured, largest (about −40 %) near TC.

### D-02: LMR below TC

**Check.** Seen in Fig. 6(a). The attribution is stated as likely; orbital MR from misalignment is another candidate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 6(a)
- **Summary:** The sign change is seen at 3 K; the hedged magnetic attribution is plausible but untested.

### D-03: Planar MR

**Check.** A spread of about 13 % at 14 T, small against the out-of-plane angle dependence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6(d)
- **Summary:** Values at 14 T lie between about 945 and 1080 %.

### D-04: MR and topology

**Claim (verbatim).** "These results are consistent with the presence of topologically nontrivial electronic states" (Sec. 3.3)

**Internal evidence.** Negative LMR is largest near TC and turns positive at 3 K, deep in the FM state where the Weyl calculation applies. A positive MR off axis and an isotropic planar MR are generic.

**Literature.** Apparent negative LMR from jetting is documented [C-002].

**Alternatives.** Suppression of spin-disorder scattering; jetting; neither excluded.

**Standard practice.** Jetting tests and analysis of magnetoconductivity versus angle (P-10).

**Strongest reading.** The data do not contradict topological states; they do not indicate them. The paper caveats this, hence Minor here; its use in the conclusions is D-13.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6; C-002
- **Would settle it:** Multiple-contact measurements and a non-magnetic analogue.
- **Summary:** Nothing in the MR discriminates topology: the negative LMR tracks magnetic ordering and current jetting is not excluded; the paper itself says LMR is not definitive.

### D-05: Phase formula

**Claim (verbatim).** "The total phase is given by ϕ = ϕB /2π+ϕD , where ϕB is the Berry phase and ϕD is an additional phase shift." (Sec. 3.3, LK formula)

**Internal evidence.** The paper writes Δρ/ρ0 ∝ cos[2π(F/B − ϕ)] with ϕ = ϕB/2π + ϕD and no Onsager 1/2. Digitizing Fig. 7(a), the red curve is Δf ∝ +cos[2π(F/B − 0.31)] (F ≈ 324 T), so the formula was applied to the TDO frequency itself. If Δf falls as ρ rises (assumption, not stated in the paper), the sign reversal supplies the half period.

**Literature.** Li et al. give ρ ∼ cos[2π(F/B + φ)], φ = −1/2 + φB/2π + φ3D, with φ3D = −1/8 at a maximum and +1/8 at a minimum for electrons, signs reversed for holes [C-001, read as arXiv:1801.05709v2].

**Alternatives.** None for the formula as written for Δρ.

**Standard practice.** State the signal–resistivity relation and carrier sign (P-8).

**Strongest reading.** Applied to Δf with an electron-like minimum orbit, the formula returns the standard |ϕB|.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: Sec. 3.3, Fig. 7(a)
- **Would settle it:** Write the formula for the fitted signal, with its conventions.
- **Summary:** As written for resistivity the formula lacks the Onsager 1/2; applied to the TDO frequency, as Fig. 7(a) shows was done, the signal sign can supply it.

### D-06: Fan intercept

**Claim (verbatim).** "Linear extrapolation of the Landau indices yields an intercept of n0 = 0.30" (Sec. 3.3, Fig. 7(b))

**Internal evidence.** Linear fits to pixel positions: points of Fig. 7(b), n0 = 0.35 ± 0.07 (F = 322 T); arrows of Fig. 7(a), 0.18 ± 0.11; minima of the red fit curve, 0.21 (F = 324 T). The line in the inset crosses at 0.30. Indices 12–21 require extrapolating far to n = 0: ∂n0/∂F ≈ −0.05 per tesla.

**Literature.** Not needed.

**Alternatives.** The fast β oscillations riding on α shift apparent minima.

**Standard practice.** Report the fit error, and filter before locating minima (P-7).

**Strongest reading.** n0 ≈ 0.3 with about ±0.1 uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(a), (b)
- **Would settle it:** Publish minima positions and the fit with errors.
- **Summary:** The intercept is near 0.3 but carries no uncertainty: my readings give about 0.35 from the plotted points and 0.2 from the fitted curve.

### D-07: Berry phase from LK fit

**Claim (verbatim).** "giving a Berry phase of 0.83(6)π." (Sec. 3.3, Fig. 7(a))

**Internal evidence.** The red curve of Fig. 7(a), digitized, reproduces the number: ϕ = 0.31, ϕB = 2π(0.31 + 1/8) = 0.86π. With Δf falling as ρ rises (assumption) and a minimum cross-section (Sec. 3.2), the standard relation gives |ϕB| = 0.86π for electrons but 0.36π for holes [C-001]. The carrier type of α is not stated; TD, g, m* used and field range are not given; the fit is to data with a strong fast component.

**Literature.** Convention from [C-001].

**Alternatives.** The opposite signal relation adds π; susceptibility oscillations in a magnetic sample could shift the TDO phase.

**Standard practice.** Filtered single-frequency fit with stated conventions (P-8).

**Strongest reading.** The fitted phase corresponds to |ϕB| ≈ 0.8π if α is electron-like.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(a); Sec. 3.2-3.3; C-001
- **Would settle it:** State carrier type and signal relation; report all fit parameters.
- **Summary:** The plotted fit reproduces the number, but it equals the Berry phase only for an electron-like orbit under an unstated signal relation; a hole-like orbit gives about 0.36π.

### D-08: Nontrivial Berry phase

**Claim (verbatim).** "a Berry phase close to π in quantum oscillations" (Abstract ("non-zero Berry phase"); Sec. 3.3; Sec. 4)

**Internal evidence.** Both methods use one data set, so their agreement is not independent. Assuming Δf minima are resistivity maxima and a minimum cross-section (Sec. 3.2), φB = 2π(φ + 1/2 − φ3D), φ3D = +1/8 (electrons) or −1/8 (holes) [C-001]. Fitted curve of Fig. 7(a) (φ = 0.19–0.21): |φB| ≈ 0.85π (electrons) or 0.35π (holes). Fan (n0 = 0.30): 0.65π or 0.15π; the paper's fan conversion 2π(n0 + 1/8) = 0.85π does not follow. n0 = 0.20–0.39 moves the fan values by about ±0.2π. The opposite signal relation adds π to each. Carrier type and signal relation are not stated.

**Literature.** Convention from reference 39 [C-001].

**Alternatives.** A trivial band with a susceptibility contribution to the TDO phase; no link between the α orbit and the calculated crossings along Γ–A is shown.

**Standard practice.** Stated carrier sign, signal relation, extremum type, and a check on a pocket of known trivial phase (P-8).

**Strongest reading.** The fitted α phase indicates a non-zero Berry phase under the usual TDO relation; it is close to π only if the α orbit is electron-like.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; Sec. 3.2-3.3; C-001
- **Would settle it:** Determine carrier sign and the Δf–ρ relation (Hall data and simultaneous SdH); compute the Berry phase of the α orbit from the FM bands.
- **Summary:** A non-zero phase follows from the fit under the usual TDO relation, but "close to π" needs an electron-like orbit, which is not stated; a hole-like one gives 0.15–0.35π.

### D-09: Weyl points

**Claim (verbatim).** "the existence of two pairs of Weyl points near the Fermi level as revealed from the calculated electronic structures" (Abstract; Sec. 3.3, Fig. 8(b))

**Internal evidence.** Enlarging Fig. 8(b): the bands in the left square cross; those in the right square (k ≈ 0.571, E ≈ 0.047 eV) repel, leaving a visible gap of about 1.5 meV. With mirror partners at ±kz the figure supports one pair, unless "two pairs" refers to points not shown. The points lie about 50 meV above EF. No Wilson loop, Chern number or surface states are shown, although the methods mention surface-state calculations.

**Literature.** Not needed.

**Alternatives.** A true crossing off the plotted line, or a plotting or interpolation gap, cannot be excluded from the figure.

**Standard practice.** Irreducible representations, chirality and node coordinates (P-12).

**Strongest reading.** The calculation has at least one band crossing along Γ–A near EF that is a candidate Weyl point.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(b)
- **Would settle it:** List node coordinates, energies and chiralities, with a zoom of each.
- **Summary:** Of the two marked points, only the left is a crossing; the right one shows a gap of about 1.5 meV, and no chirality is computed.

### D-10: Orbital character

**Check.** Fig. 8(a) shows d_z2 and d_xz; d_yz is not plotted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 8(a)
- **Summary:** Projections show d_z2 and d_xz weight on the crossing bands and f weight far from EF.

### D-11: Magnetic ground state

**Check.** The result agrees with the measured easy axis, but energies and configurations are not shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.3
- **Would settle it:** Table of configurations and energies.
- **Summary:** No total energies or list of configurations is given.

### D-12: Role of the honeycomb

**Check.** No comparison lattice, tight-binding or symmetry argument links the crossing to the honeycomb.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3, Fig. 8
- **Would settle it:** Symmetry analysis of the crossing bands.
- **Summary:** Nothing ties the crossing along Γ–A to the honeycomb geometry.

### D-13: Topological material

**Claim (verbatim).** "provide strong evidence for nontrivial topology in Ce2 Zn6 Ge3" (Abstract; Sec. 4 ("clearly established"))

**Internal evidence.** Negative LMR follows magnetism (D-04), the Berry phase is near π only for an unstated carrier type and is not tied to any node (D-08), and Fig. 8(b) shows a candidate crossing only (D-09). Section 3.3 itself says negative LMR is not definitive and that more experiments are needed; Sec. 4 says "clearly established".

**Literature.** Jetting [C-002] and phase conventions [C-001] bear on both experiments.

**Alternatives.** Spin-disorder scattering; trivial phase; crossing with no measurable consequence 50 meV above EF.

**Standard practice.** A topology claim normally rests on a discriminating experiment or characterized nodes (P-3, P-12).

**Strongest reading.** A calculation suggests Ce2Zn6Ge3 may host Weyl crossings; experiment neither confirms nor excludes it. The narrower statement about the calculation is judged as D-09.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 6-8; Sec. 3.3; C-001; C-002
- **Would settle it:** Spectroscopy of the nodes or surface arcs, or a sound Berry-phase analysis on an orbit shown to enclose a node.
- **Summary:** The two experimental signatures do not discriminate topology, and the calculation is not characterized; "strong evidence" and "clearly established" are not reached.

## Group D summary

- Verdicts: 4 Supported, 4 Partially Supported, 3 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-09, D-13
- Registry changes made in this phase: none
