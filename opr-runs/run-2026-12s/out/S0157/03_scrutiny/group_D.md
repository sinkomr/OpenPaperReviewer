# Phase 3: Group D, Alternatives, theory and mechanism

### D-01: Eu XLD anisotropy excludes a structural origin

**Claim (verbatim).** "reveal a small, albeit finite, anisotropy, which is on the other hand anti-correlated to the XMCD integral: it is larger when the XMCD-derived orbital contribution is quenched (P↓)" (Sec. III, p.8; SI Fig. S4)

**Internal evidence.** The plot legend in Fig. S4 reads red = P↓, blue = P↑; the caption reads blue = P↓, red = P↑. The blue curve has the larger peak-to-peak M5 feature (about 0.012 against 0.009, read from the plot). The claim holds with the caption's colours, which SI Note 3 and Sec. III also follow. The red curve also carries a pre-edge offset.

**Literature.** Not applicable.

**Alternatives.** Normalization or baseline offset between the two sequential measurements.

**Standard practice.** Consistent labels and an offset-corrected amplitude (P-8).

**Defence.** Caption, SI Note 3 and main text (p.8) all give P↓ the larger amplitude; only the plot legend differs, so the legend is probably the slip.

**Strongest reading.** The Eu XLD differs slightly between states, with P↓ larger if the caption is right; this rests on one unrepeated pair.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Fig. S4
- **Would settle it:** Corrected legend and baseline-subtracted Eu XLD with repeats.
- **Summary:** Legend and caption of Fig. S4 assign opposite colours; the claim holds with the caption's assignment, from one pair of spectra.

### D-02: Van Vleck Eu3+ excluded

**Check.** SI Note 4 gives −0.03 µB per Eu3+; times 10% this is negligible. The simulation uses an in-plane field while the data are at 60° incidence (note).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI Fig. S5
- **Summary:** Simulation gives -0.03 µB per Eu3+, of wrong sign and small.

### D-03: Exchange-enhanced Eu3+ excluded

**Check.** The 10% Eu3+ with −50 meV exchange predicts negative features near 1134 and 1160 eV that the 6 T data do not show (Fig. S6). The test is at 6 T only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI Fig. S6
- **Summary:** Predicted negative features are absent from the 6 T data.

### D-04: Artefacts and trivial origins excluded

**Claim (verbatim).** "Having excluded experimental artifacts as well as structural and trivial ionic explanations, the origin of the finite Eu XMCD magnetic orbital signal and its dependence on the FE-polarization require consideration of the electronic structure" (Sec. III, p.8)

**Internal evidence.** What is tested: pre-edge line choice (Fig. S1), Eu3+ (Figs. S5, S6), a qualitative 4f anisotropy argument (Fig. S4, see D-01). Not tested: fluorescence-yield distortion, post-edge baseline, repeatability, a control sample without ferroelectric substrate, an Eu2+ reference.

**Literature.** FY is a known route to sum-rule error [C-001].

**Alternatives.** Listed above.

**Standard practice.** Each ordinary alternative needs a measurement (P-4).

**Defence.** The paper does address some artefacts: drain-current effects (TFY, p.3), self-absorption (p.3) and the pre-edge line (SI Note 1).

**Strongest reading.** Eu3+ explanations, drain-current effects and self-absorption are reasonably excluded; the other artefacts are not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III, SI Notes 1-4; C-001
- **Would settle it:** TEY data, an Eu2+ reference and a non-ferroelectric control.
- **Summary:** Detection-mode, baseline-convergence and energy-drift artefacts are not tested.

### D-05: Ti-3d and Eu-5d moments rise alike

**Claim (verbatim).** "Once the Ti-dxz,yz bands become populated, both moments increase rapidly and exhibit nearly identical carrier-density dependence, indicating their common origin in the orbital polarization of the itinerant electrons." (Sec. III, p.9; Fig. 6)

**Internal evidence.** Read from Fig. 6 (ηdf=0, ±0.002): Ti3d 0.003 → 0.07 µB; Eu5d 0.107 → 0.128 µB. The Eu5d axis starts near 0.105, so only the shapes can be compared by eye. About 80% of the Eu5d moment at the upper end is present with the Ti moment near zero.

**Literature.** Not needed.

**Alternatives.** The Eu5d offset comes from something other than itinerant Ti carriers (for example the strong Eu SOC with exchange).

**Standard practice.** Plot both from zero and compare increments (P-8).

**Defence.** The onset and shape of the two rises are similar, the axis is labelled, and the paper attributes the larger Eu5d value to its stronger spin-orbit coupling (p.9). This answers the shape statement, not the common origin of the large Eu5d offset.

**Strongest reading.** Both rise with filling with a similar onset; only about 0.02 µB of the Eu5d value varies, roughly a third of the Ti increase.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a,b
- **Would settle it:** Fig. 6 replotted from zero, with the Eu5d moment decomposed by origin.
- **Summary:** Similar rise in shape, but only about 0.02 µB of the Eu-5d moment follows filling; most of it is a filling-independent offset.

### D-06: Hybridization alone is too small

**Check.** Fig. 6c stays below 0.016 µB. The tight-binding model lists spin-orbit coupling only for d shells (SI Note 6), so the 4f value is model-specific.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c
- **Summary:** Within the stated model the 4f moment stays below 0.02 µB.

### D-07: Two-level model gives a 4f orbital moment

**Claim (verbatim).** "the Eu orbital moment originates from the admixture with the orbital active 4f6 5d1 configuration." (Sec. III, p.9; Eqs. (2),(3); SI Note 5)

**Internal evidence.** The basis is |4f7⟩ (L=0) and one |4f6 5d1⟩ multiplet with total L=5, coupled by an axially symmetric potential ηdf, with no magnetic field, spin or spin-orbit term. An axial potential preserves M, so only the M=0 member can mix with L=0. For M=0, ⟨Lz^f⟩ = 0 by the Wigner-Eckart theorem (⟨Lz^f⟩ ∝ M). Equivalently, a real Hamiltonian with a non-degenerate ground state has ⟨L⟩ = 0. Eq. (3), µf = 3|b|² µB, multiplies the weight of the 4f6 configuration by L=3; that is a magnitude, not a projection, and it carries no sign relative to the field.

**Literature.** Textbook orbital quenching; no outside source needed.

**Alternatives.** A model including field, exchange and spin-orbit coupling might give a small moment; none is computed.

**Standard practice.** Compute ⟨Lz⟩ and ⟨Sz⟩ from a multiplet Hamiltonian with field (P-13).

**Strongest reading.** Configuration mixing puts weight into states with non-zero L; no net orbital moment follows.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (2),(3); SI Note 5
- **Would settle it:** Multiplet calculation with SOC and exchange field reporting ⟨Lz^f⟩.
- **Summary:** The stated Hamiltonian is time-reversal even with a non-degenerate ground state, so it gives zero orbital moment.

### D-08: Parameter condition for 0.6 µB

**Check.** With ∆ = 2η/√3, ∆/√(∆²+4η²) = 1.155/2.309 = 0.50, so Eq. (3) gives µ = 1.5 × 0.50 = 0.75 µB; 0.6 µB needs ∆ = 1.5η. SI Note 5 also prints the moment as (3µB/2)|b|², half of Eq. (3), which would give 0.375 µB. Neither gives 0.6.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Note 5, Eq. (3)
- **Summary:** Inserting the stated condition into Eq. (3) gives 0.75 µB, not 0.6.

### D-09: Orbital moment transferred to Eu via 5d-4f hybridization

**Claim (verbatim).** "induced by the orbital magnetization of the q2DEG projected onto Eu-5d states and detected at the Eu-M4,5 edge through Eu-5d/Eu-4f hybridization in the inversion-symmetry-broken interface." (Abstract; Sec. III)

**Internal evidence.** (1) Fig. 6c: hybridization gives < 0.02 µB and changes with ηdf negligibly. (2) The rescue model cannot give ⟨Lz⟩ ≠ 0 (D-07). (3) Order of magnitude (a check on literal transfer only, since orbital moment is not conserved and carriers could merely tune the Eu state): 2 uc of EuTiO3 hold 2/(3.905 Å)² = 1.31e15 Eu/cm² (assumed lattice constant). The Fig. S2 change, 0.174 − 0.039 = 0.135 µB/Eu, is 1.8e14 µB/cm². The paper gives the carrier change as 1e13 cm-2 (SI Note 1), so each added carrier would have to supply about 18 µB; a Ti t2g or Eu 5d electron supplies at most of order 1 µB. Eu M4,5 absorption probes 4f, not 5d.

**Literature.** Not needed for the arithmetic.

**Alternatives.** A gate-dependent yield or baseline artefact needs no such transfer.

**Standard practice.** A moment budget closing between carriers and Eu (P-13).

**Defence.** Cited ab-initio work supports Ti-Eu5d hybridization [C-005], and Fig. 6b shows the Eu5d moment rising with filling. Neither gives a 4f moment of the reported size.

**Strongest reading.** Gating changes Ti band filling; no quantitative route from it to the reported Eu signal is shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 6, Eqs. (2),(3), SI Note 1
- **Would settle it:** Eu 5d orbital moment measured at the L2,3 edges, and a symmetry-correct multiplet calculation.
- **Summary:** The paper's tight-binding 4f moment is far too small and the two-level model gives none, so no working transfer route is shown.

### D-10: Parameters reproduce the experiment

**Claim (verbatim).** "a finite hybridization of ηdf ≃ 0.2eV together with reasonable values of ∆ef f between 0.4 and 0.6 eV will give rise to an orbital moment for Eu-4f in the 0.25 to 0.4 µB /Eu range, in reasonable agreement with the experiment." (Sec. III, p.10)

**Internal evidence.** Eq. (3) with η=0.2 eV gives 0.44 µB (∆=0.4) and 0.25 µB (∆=0.6). Neither parameter is derived, and Fig. 6 uses η=0.15 eV. The 'experiment' is 0.6 µB at 6 T and about 0.17 µB at +80 V and 0.5 T (Fig. S2).

**Literature.** Not needed.

**Alternatives.** Any value from 0 to 1.5 µB can be obtained.

**Standard practice.** Independent estimates of ηdf and ∆ (P-13).

**Strongest reading.** None beyond the formula's arithmetic.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-07
- **Basis:** paper: Eq. (3), Sec. III
- **Would settle it:** Ab initio or spectroscopic values of ηdf and ∆.
- **Summary:** Free parameters are chosen to match, in a model that yields no moment; the target value is also given as 0.6 µB.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-09
- Registry changes made in this phase: none
