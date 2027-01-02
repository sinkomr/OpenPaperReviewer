# Group C

### C-01: KNLs on Γ–Z and X–P

**Claim (verbatim).** "We find that CeAuAl3 hosts KNLs in the Γ-Z and X-P directions, protected by time-reversal and mirror symmetries." (abstract; Fig. 4a)

**Internal evidence.** I4mm has mirrors through both lines; Figs. 1c and 4a show degenerate pairs.

**Literature.** Xie et al. show all non-centrosymmetric achiral crystals with SOC have such lines [C-004]; Wang et al. find the same lines in isostructural CeCoGe3 [C-005].

**Alternatives.** None: the degeneracy is symmetry-enforced for the paramagnet.

**Standard practice.** No spectroscopy is offered; none is needed for the symmetry statement (P-6).

**Strongest reading.** Established by symmetry for paramagnetic CeAuAl3. It holds for any I4mm crystal with SOC.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-004; C-005; paper: Fig. 4a
- **Summary:** Symmetry-required degeneracies, as stated.

### C-02: 4f states move KNLs to E_F

**Claim (verbatim).** "Including these Ce 4f states moves the KNLs close to the Fermi energy (as shown in the Supplementary Materials Fig. S6a)." (II, p. 4)

**Internal evidence.** Fig. S6a with itinerant 4f shows narrow bands near E_F; Fig. 4a without 4f already has Γ–Z bands crossing E_F. Bands are not labelled, no U or DMFT is stated.

**Literature.** Deyerling et al. treat localized 4f by DFT+U and also consider itinerant 4f [C-008, abstract]. Wang et al. need DMFT for the Kondo renormalization in CeCoGe3 [C-005].

**Alternatives.** Narrow bands near E_F in plain GGA with itinerant f are a known generic feature, not a Kondo effect.

**Standard practice.** State the functional, U and which bands carry the nodal lines (P-14).

**Strongest reading.** Treating 4f as itinerant adds narrow, KNL-degenerate bands near E_F.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, S6a
- **Would settle it:** DFT+DMFT spectral function with the Γ–Z states marked.
- **Summary:** Narrow f bands appear, but this is not a calculation of Kondo renormalization.

### C-03: Kondo effect brings KNLs to the Fermi surface

**Claim (verbatim).** "This underscores the role of the Kondo correlations in bringing the KNLs at the Fermi surface rather than at accidental energies, as would be expected without correlations." (abstract)

**Internal evidence.** Fig. 4a (4f in the core, so no f correlations) already shows degenerate Γ–Z bands crossing E_F. A nodal line disperses over a range of energies, so it crosses E_F wherever its bandwidth spans it. The support offered is DFT without Kondo physics and a toy slave-boson model whose parameters were chosen to mimic DFT. The transport argument for a Kondo onset fails (B-12).

**Literature.** Xie et al. state that KNLs give touching points on the Fermi surface at any Fermi energy if it encloses the relevant TRIMs [C-004]. Wang et al. show flat Γ–Z and X–P lines within 10 meV of E_F in CeCoGe3 by DFT+DMFT [C-005], so the idea is plausible.

**Alternatives.** KNLs cross the Fermi surface through ordinary conduction bands, without correlations.

**Standard practice.** Needs a correlated calculation or spectroscopy for CeAuAl3 (P-6, P-14). The authors note ARPES resolution is a limit.

**Strongest reading.** Heavy quasiparticle bands in CeAuAl3 must obey the same symmetry, so Kondo-renormalized KNLs near E_F are plausible but not shown; the toy model illustrates a possibility.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, Fig. 1c; C-004
- **Would settle it:** DFT+DMFT for CeAuAl3 showing the Γ–Z doublet within about k_B T_K (0.3 meV) of E_F, or ARPES on it.
- **Summary:** No calculation or measurement for CeAuAl3 shows Kondo correlations placing KNLs at E_F, and KNLs reach E_F without them.

### C-04: Toy model features

**Check.** Fig. 1c has bands crossing zero near Γ, and CeAuAl3 is a metal with bands at E_F in Fig. 4a, so "a gap around the Fermi energy" is at best a partial hybridization gap. Parameters were picked to mimic DFT and no quantitative comparison is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** Overlay toy and DFT bands.
- **Summary:** Qualitative resemblance is limited and feature (i) is not clear.

### C-05: Zeeman term splits KNLs

**Check.** Fig. 1c and Eq. S9. A Zeeman field breaks time reversal and splits the Kramers pair, as expected. The field direction used is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Expected and shown; state the direction of M.

### C-06: DFT AHC for m ∥ b

**Check.** Fig. 4c: σ_zx ≈ 240 S/cm at E_F (text: about 220); σ_xy, σ_yz ≈ 0, as symmetry requires for m ∥ b. σ_zx falls to zero about 0.3 eV above E_F, so it is sensitive to E_F.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Figure shows what is claimed.

### C-07: Quantitative match with DFT

**Claim (verbatim).** "This intrinsic value quantitatively matches the DFT calculations and can be attributed to Berry curvature engendered by the KNLs." (III, p. 6)

**Internal evidence.** DFT: 220 (text) or about 240 (Fig. 4c); experiment: 160. The difference is 40–50 %. The Results call the agreement "qualitative", the Discussion "quantitative". The experimental value assumes ρ_zz = ρ_xx; no k-mesh, U or convergence is given.

**Literature.** —

**Alternatives.** DFT flat 4f bands at a plain GGA level need not give the right E_F; agreement within tens of percent can occur by chance.

**Standard practice.** Give convergence and E_F sensitivity (P-14, P-15).

**Strongest reading.** Same order of magnitude in the allowed tensor component.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5, p. 6, Fig. 4c
- **Would settle it:** Converged AHC with correlation treatment and E_F sweep at meV resolution.
- **Summary:** A 40–50 % difference is order-of-magnitude agreement, and no analysis ties it to KNLs.

### C-08: σ_xy and the H ∥ c null

**Claim (verbatim).** "DFT calculations indicate a negligible anomalous Hall conductivity σxy . This is consistent with our magnetotransport measurements, which show no AHE contribution to the Hall resistivity ρyx … for I || a and H || c" (II, p. 5)

**Internal evidence.** The DFT is for m ∥ b, where σ_xy vanishes by symmetry. It says nothing about H ∥ c, which would need m ∥ c. Fig. S4c looks linear on its scale, although M ∥ c is curved (A-10); with S ≈ 0.07 µΩ cm/µB the curvature expected in ρ_yx is only a few times 0.001 µΩ cm, likely below what the plot can show (reviewer estimate).

**Literature.** —

**Alternatives.** A small AHE hidden in the linear ρ_yx.

**Standard practice.** Calculate m ∥ c; show the residual from a straight line (P-3).

**Strongest reading.** No AHE is resolved in ρ_yx on the plotted scale.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c, S4a, S4c
- **Would settle it:** σ_xy calculated with m ∥ c and residuals of ρ_yx.
- **Summary:** The m ∥ b calculation cannot be compared with an H ∥ c measurement.

### C-09: AHE from gapped KNLs

**Claim (verbatim).** "Breaking of these crystalline symmetries, along with time-reversal symmetry via spin polarization, lifts the KNL degeneracy, which, in turn, generates Berry curvature resulting in an intrinsic anomalous Hall effect (AHE)." (abstract)

**Internal evidence.** Fig. 4c integrates over all occupied states; no k-resolved Berry curvature, no decomposition and no map of which splittings contribute. Fig. 1c shows splitting in a toy model only.

**Literature.** Xie et al. discuss KNL splitting on breaking symmetry [C-004].

**Alternatives.** Any spin–orbit split bands and avoided crossings in the magnetized metal give σ_zx; for m ∥ b the component is allowed regardless of KNLs. Nothing excludes this. The experimental mechanism is also not fixed (B-09).

**Standard practice.** Show Berry curvature in k-space near Γ–Z and X–P and its share of σ_zx (P-4, P-15).

**Strongest reading.** Magnetization lifts the KNL degeneracy and an intrinsic σ_zx is allowed and found in DFT; the share due to KNLs is unknown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, 4c
- **Would settle it:** k-resolved Berry curvature and its integral within tubes around the KNLs.
- **Summary:** The link from KNLs to the measured AHE is not demonstrated.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-09
- Registry changes made in this phase: C-07 marked not headline
