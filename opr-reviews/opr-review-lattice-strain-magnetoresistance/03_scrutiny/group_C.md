# Group C: Thickness dependence and strain

Re-read: p.3–4 text, Fig. 3 rendered at 400 dpi, Fig. 4(b).

Values read from Fig. 3 (± about 0.002 μΩ·cm and ± 0.03 %):

| Film | t (nm) | ρε (μΩ·cm) | ε (%) | ρε/ε |
|---|---|---|---|---|
| Fe85Mn15 | 3 | 0.112 | 2.38 | 0.047 |
| | 5 | 0.100 | 2.20 | 0.045 |
| | 7 | 0.082 | 1.60 | 0.051 |
| | 8 | 0.069 | 1.50 | 0.046 |
| | 10 | 0.057 | 1.20 | 0.048 |
| | 20 | 0.054 | 1.20 | 0.045 |
| | 25 | 0.052 | 1.15 | 0.045 |
| | 40 | 0.044 | 1.00 | 0.044 |
| Fe50Co50 | 6 | −0.047 | 0.85 | −0.055 |
| | 10 | −0.031 | 0.70 | −0.044 |
| | 17 | −0.016 | 0.25 | −0.064 |
| | 26.8 | −0.005 | −0.03 | n/a |
| | 43.8 | −0.001 | 0.00 | n/a |

### C-01: ρε decreases with thickness

**Check.** Fig. 3(a) shows ρε falling from 0.112 μΩ·cm at 3 nm to 0.044 μΩ·cm at 40 nm, steeply up to 10 nm and slowly after. The 10-nm value (0.057) matches B-04 (0.0567). No error bars; one point per thickness; the underlying curves for 3 and 40 nm are in Supplemental Note S3 (not supplied). The trend is large compared with any plausible reading error.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: Strain follows the same thickness dependence as ρε in Fe85Mn15

**Claim (verbatim).** "The strain exhibits nearly the same thickness dependence as ρε [Fig. 3(a)], revealing a close correlation between the additional MR and epitaxial strain." (p.3–4)

**Internal evidence.** The dual axes of Fig. 3(a) start at 0.03 μΩ·cm and about 0.66 %, an offset that hides whether the relation passes through the origin (P-5). Reading the values (table above), ρε/ε stays between 0.044 and 0.051 μΩ·cm per % over all eight films: the two quantities are close to proportional, including the plateau between 10 and 25 nm where both stay nearly constant. That is a stronger correlation than a shared monotonic decrease. No uncertainties on either quantity (P-18), and the proportionality holds only for the strain reference actually used, which is not stated (A-03).

**Literature.** Strain-linear AMR parameters are expected in tetragonally distorted cubic ferromagnets [C-001].

**Alternatives.** Any quantity that falls with thickness correlates with strain. A pure interface (1/t) term would predict ρε(40 nm) ≈ 0.112 × 3/40 ≈ 0.008 μΩ·cm, far below the observed 0.044, so a single 1/t term does not fit; the plateau favours a bulk-like quantity such as residual strain. This addresses the correlation, not its cause (C-05).

**Standard practice.** Error bars and a plot of ρε against ε with a fit would show the relation directly.

**Strongest reading.** As written, for the strain values as computed.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-03: |ρε| tracks strain in Fe50Co50, with opposite sign

**Claim (verbatim).** "In contrast to Fe85Mn15, ρε is negative in Fe50Co50, while its magnitude |ρε| again closely tracks the evolution of the out-of-plane lattice strain." (p.4)

**Internal evidence.** Fig. 3(b) plots −ρε (positive values) against ε; |ρε|/ε is 0.044–0.064 over the three strained films, and both go to about zero above 26.8 nm. Five films only, no error bars; representative curves in S5 (not supplied). The sign of ρε is shown only through the axis label "−ρε".

**Alternatives.** As for C-02; in addition the geometric size effect has the sign of ρε here (B-07).

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-04: Relaxation above 26.8 nm, strain near zero, ρε vanishes

**Claim (verbatim).** "Moreover, Fe50Co50 exhibits more rapid strain relaxation: above 26.8 nm, the lattice constant becomes nearly thickness independent, the residual strain approaches zero, and ρε concomitantly vanishes." (p.4)

**Internal evidence.** Two films (26.8 and 43.8 nm) show ε ≈ −0.03 % and 0.00 %, and |ρε| ≈ 0.005 and 0.001 μΩ·cm. That the lattice constant stops changing and ρε becomes small is shown. That the strain is zero requires a bulk Fe50Co50 reference, which the paper does not state (A-03); "thickness independent" rests on two points.

**Alternatives.** If the reference were off, the thick films would carry a constant residual strain with ρε ≈ 0, which would weaken the strain attribution; nothing shown rules this out.

**Strongest reading.** Above 26.8 nm the out-of-plane spacing stops changing and ρε becomes negligible; that this state is strain-free is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b); p.3 (no reference value for Fe50Co50)
- **Would settle it:** the bulk Fe50Co50 lattice constant used, with in-plane and out-of-plane lattice parameters of the thick films.

### C-05: Lattice strain is "the key structural parameter controlling this MR response"

**Claim (verbatim).** "The close correspondence between the magnitude of ρε and lattice strain in two distinct ferromagnetic materials, together with the disappearance of ρε upon strain relaxation, identifies lattice strain as the key structural parameter controlling this MR response." (p.4)

**Internal evidence.** C-02 to C-04 give a close correlation in two thickness series. Strain was varied only through thickness. Thickness also changes the ratio of interface to volume, roughness and morphology, the resistivity and mean free path, and the size-effect contribution; none of these is reported against ρε. No film of the same thickness and different strain (other substrate, buffer layer, or piezo-strain) and no film of the same strain and different interfaces is shown. One device per thickness, no replicate growths (P-43, P-44).

**Literature.** [25] [C-002] and [24] [C-003] attribute an mz² term of exactly this symmetry to an interfacial field; [27] [C-004] reports thickness-dependent changes of the angular MR correlation in Fe films due to "thickness, texture, interface, and morphology". [C-001] shows AMR parameters of (Ga,Mn)As changing systematically with strain when strain was set independently of thickness, by templates; that design is what would isolate strain here.

**Alternatives.** (1) Interfacial field: falls with thickness; a pure 1/t form fits the Fe85Mn15 plateau poorly (C-02), but a combination of interface and strain terms cannot be excluded from these data. (2) Geometric size effect in Fe50Co50 (B-07). (3) Thickness-dependent resistivity changing the relative weight of mechanisms: not reported. The near proportionality in Fe85Mn15 and the null in relaxed Fe50Co50 favour strain; they do not isolate it.

**Standard practice.** P-9, P-10, P-11, P-45: for a tier-3 causal attribution, an independent way of changing strain at fixed thickness is the expected test.

**Strongest reading.** In both alloys, the additional MR scales closely with the measured out-of-plane strain across thickness series, and is negligible where the lattice is relaxed; strain is the most direct candidate, but it is not separated from other thickness-dependent factors.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p.4; C-001; C-002; C-004
- **Would settle it:** films of one thickness with different strain (different substrates or buffers, or piezoelectric strain), showing ρε following ε at fixed t.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05 (F-01, F-02)
- Registry changes made in this phase: none
