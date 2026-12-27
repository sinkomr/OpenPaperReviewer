# Group B: Landau-level spectroscopy

### B-01: Fully symmetry-broken LL spectrum

**Claim (verbatim).** "Local compressibility measurements resolve a fully symmetry-broken Landau-level spectrum" (Abstract; p. 3: "We resolve symmetry-broken states up to |νLL| = 14 and cyclotron gap up to at least |νLL| = 42")

**Internal evidence.** Fig. 1d shows dense incompressible peaks dispersing linearly from n = 0 up to ~9 T. Fig. 2a (4.4-8 T) shows an incompressible peak at every integer filling from νLL = −2 to 10 (apart from the interruptions that the paper attributes to transitions), and Fig. S2c shows the same in device D2. The Wannier diagram (Fig. 1e) labels only a subset of lines (−42 … 46, mostly even and multiple-of-four values), so the statement that symmetry-broken states reach |ν| = 14 cannot be checked line by line from the labels. It is consistent with the density of lines shown. "Fully" holds for the integer fillings resolved near the charge neutrality point at 4-8 T. It is not shown across the whole fan: at low field and high |ν| only the cyclotron gaps are labelled.

**Literature.** All symmetry-broken integer states have been resolved in high-mobility Bernal trilayer [21] [C-003], so the observation in a pentalayer is plausible.

**Alternatives.** Peaks at non-integer slopes from the moiré superlattice (D2) or from tip-induced dots. In D1, the slopes in Fig. 2a are integer and fixed in νLL, which rules out density-independent artefacts.

**Standard practice.** A Wannier diagram labelling each resolved line, with the field above which it is resolved, would let a reader check |ν| = 14. This is optional.

**Strongest reading.** Integer-filling incompressible states are resolved at every filling from −2 to 10 at fields of a few tesla, and up to |ν| ≈ 14 according to the text, showing that spin and valley degeneracies are fully lifted in the low-lying LLs.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d,e, 2a, S2c

### B-02: Sample quality and strong interactions

**Check.** The fact that symmetry-broken integer states are resolved down to a few tesla (B-01) is the usual indicator of low disorder and interaction-enhanced gaps, as in [21] [C-003]. The claim is qualitative, and the data support it.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-03: Interruptions are LL crossings

**Check.** In Fig. 1d, peaks with different slopes intersect, and some peaks are interrupted where they meet. Crossings between LLs of the monolayer-like and bilayer-like subbands are established in Bernal trilayer graphene [20] [C-005] and [21] [C-003], and they are predicted for pentalayers [19] [C-007]. Interpreting the interruptions as crossings is the standard reading.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-04: Reconstruction of the many-body LL spectrum

**Claim (verbatim).** "a unique strength of our technique is its ability to reconstruct the many-body LL spectrum shown in Fig. 1f" (p. 3)

**Internal evidence.** The Methods describe integrating dµ/dn over n at each B to obtain µ, and plotting dn/dµ against µ. To handle negative compressibility, "each affected inverse compressibility trace was shifted upward by a constant before integration, and the displayed dn/dµ was set to zero in regions where the original dµ/dn was negative". Neither the constant nor which traces were affected is stated. The paper admits that this "increases the magnitude of the reconstructed chemical potential", and asserts that the values remain "comparable to those obtained from d.c. chemical potential measurements", but shows no such comparison. The energy axis of Fig. 1f is therefore distorted by an unstated amount in exactly the region (near 5.5 T, low n) where the crossings of interest lie. Elsewhere, integrating dµ/dn is a standard way to obtain µ(n) (as in [26] [C-006]).

**Alternatives.** Level "crossings" in the reconstructed spectrum could be shifted or created by the modification. Away from the modified region the spectrum is a direct transformation of the data.

**Standard practice.** Comparison with the dc µ that the feedback already records (Methods) and a statement of the shift (P-11, P-33).

**Strongest reading.** Fig. 1f is a qualitative map of LL dispersion and crossings. Its energy scale is not quantitative near the negative-compressibility region.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods "Reconstruction of Landau level spectrum"; Fig. 1f
- **Would settle it:** overlay of the integrated µ(n) on the dc µ(n) recorded by the feedback loop at the same fields, with the shift constant stated.

### B-05: Assignment of crossing levels

**Claim (verbatim).** "This assignment enables us to determine, for each crossing in the measured spectrum, which two levels are brought into coincidence, and hence which states compete at the transitions." (p. 3)

**Internal evidence.** The labels (M, b, B; N) in Fig. 1f are "based on the band structure information inferred from the zero-field analysis". No calculated LL spectrum with the Methods parameters is overlaid on Fig. 1f or Fig. 1d to show that the labelled crossings fall at the predicted fields and densities. The colours in Fig. 1f are drawn on by hand. The zero-field constraint itself is partial (A-04, A-06), and the energy axis is distorted (B-04). The assignment is plausible: the slope ordering (heavy B levels flatter than light b levels) and the zeroth-LL structure of b near zero energy are consistent with the band structure. But it is not shown to be unique.

**Literature.** In trilayer graphene, LL assignments were checked by fitting crossing points with the full SWMcC Hamiltonian [21] [C-003], and [20] used computed LL spectra [C-005]. Neither check is done here.

**Alternatives.** Another labelling (for example, (b,1) in place of (B,1), or M levels involved) might fit the crossing pattern equally well, and nothing shown excludes it.

**Standard practice.** Overlay of computed single-particle LL energies on the measured fan (P-29).

**Strongest reading.** The labels are consistent with the band model but have not been tested against a computed LL fan.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; p. 3; C-003
- **Would settle it:** a calculated LL fan with the stated parameters overlaid on Fig. 1d, identifying each crossing.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-05 (C-04, D-06, D-07, E-03)
- Registry changes made in this phase: none
