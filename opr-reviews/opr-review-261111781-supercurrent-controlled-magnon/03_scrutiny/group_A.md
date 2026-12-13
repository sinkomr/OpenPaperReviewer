# Group A: Samples, setup and characterization

Re-read before this group: Sec. II, Sec. III (first paragraph), App. A, App. B; Figs. 1, 2(a), 5, 6 (rendered page images).

### A-01: YIG growth and crystallization

**Claim (verbatim).** "300-nm-thick yttrium iron garnet (YIG) (111) thin films were deposited … by radio-frequency (rf) magnetron sputtering. The as-deposited YIG films were subsequently epitaxially crystallized by annealing at 700 °C for one hour in air." (Sec. II, p. 2)

**Internal evidence.** The deposition and annealing are described. That the film is epitaxial is stated, not shown: there is no X-ray diffraction, rocking curve or TEM. The only evidence of film quality is FMR (Fig. 5): damping 0.00139 ± 0.00033 at 300 K and a narrow linewidth, which indicates crystalline, low-damping YIG and makes the statement plausible. Fig. 5(a) gives µ0Meff = 0.214 T at 300 K, a little above the bulk YIG value of about 0.18 T, which could reflect strain or anisotropy; the paper does not comment.

**Literature.** Not checked against an outside source; not needed for the verdict.

**Alternatives.** Polycrystalline or partly crystallized YIG would give larger damping than measured; the damping argues against that but does not prove epitaxy.

**Standard practice.** An XRD scan of the film is usual for a claim of epitaxy (P-17). Here no conclusion rests on epitaxy as such; magnon transport needs only good YIG, which the FMR supports. The missing XRD is a note.

**Strongest reading.** The YIG was sputtered and annealed as described and has low damping; that it is epitaxial is asserted.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II; App. A, Fig. 5
- **Would settle it:** An XRD theta-2theta scan and rocking curve of the annealed film.

### A-02: Damping increases at 2 K

**Claim (verbatim).** "We find that αdamp increases at 2 K compared to 300 K." (App. A, p. 6)

**Internal evidence.** Fig. 5(b) gives αdamp = 0.00191 ± 0.000392 at 2 K and 0.00139 ± 0.000330 at 300 K. The difference is 0.00052; the combined uncertainty is sqrt(0.000392² + 0.000330²) = 0.00051. The difference is one standard uncertainty, which does not establish an increase. What clearly changes is the inhomogeneous linewidth, 2.76 ± 0.36 mT at 2 K against −0.07 ± 0.03 mT at 300 K. The 300 K intercept is negative by about two standard uncertainties, which is unphysical for a linewidth and suggests the linear fit is not fully adequate (P-23). The fit range is 10-16 GHz only (Fig. 5(b)).

**Literature.** Serha et al. [39] (C-010) report that damping in YIG/GGG rises at low temperature, so an increase is plausible; this does not make this measurement show one.

**Alternatives.** Statistical scatter: not excluded.

**Standard practice.** A broader frequency range, or repeated measurements, would be needed to resolve a 0.0005 change (P-23).

**Strongest reading.** The FMR linewidth is larger at 2 K, mostly through the inhomogeneous part; the Gilbert damping is the same within uncertainty.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. A, Fig. 5(b)
- **Would settle it:** Linewidth data over a wider frequency range at 2 K, with the damping uncertainty reduced below the claimed change.

### A-03: GGG paramagnetism as cause

**Claim (verbatim).** "This enhancement is attributed to a paramagnetism of the GGG substrate, becoming particularly pronounced at low temperatures [39]." (App. A, p. 6)

**Internal evidence.** No measurement in the paper tests this; it rests on the citation, and the enhancement it explains is not established (A-02).

**Literature.** Serha et al. (C-010) state that "spin-wave damping in YIG/GGG increases up to tenfold due to various effects associated with impurities in YIG and parasitic influence of the paramagnetic GGG substrate". The source names GGG as one of several causes. Supports in part.

**Alternatives.** Rare-earth or Fe2+ impurity relaxation in the YIG (named in the source); not separated.

**Standard practice.** An attribution with a citation is normal for an appendix detail.

**Strongest reading.** If the damping does increase, GGG paramagnetism is one known cause.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-02
- **Basis:** paper: App. A; C-010
- **Would settle it:** A resolved damping increase (A-02), and a comparison with a film on a non-paramagnetic substrate or a temperature series.

### A-04: Coercive field

**Check.** Fig. 6 shows square local-SSE hysteresis loops at 2-5 K with switching at about ±0.2 mT after centring for the residual field, as stated. The 30 mT and 5 mT fields used are far above it.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-05: 1omega flat, 2omega angle dependent

**Check.** Fig. 1(c) shows the 2ω signal following a cosine of about ±120 nV and the 1ω signal flat within its scatter (about ±50 nV on its own axis offset by ~450 nV). The 1ω trace is noisier and offset; a small 1ω signal of tens of nV would not be visible, but the statement as made, no angular dependence observed, matches the figure.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-06: Low-temperature absence of the electrical signal

**Claim (verbatim).** "The observation that the angular dependence appears only in the 2ω component is consistent with previous studies and is attributed to a reduction of the spin mixing conductance at the YIG/Pt interface at low temperatures [24,25]." (Sec. II, pp. 2-3)

**Internal evidence.** Rests on the citations.

**Literature.** Goennenwein et al. [24] (C-008) report that "the non-local magnetoresistance vanishes at liquid Helium temperatures", but explain it by the growth of the magnon propagation length, not by the mixing conductance. Cornelissen and van Wees [25] (C-009) model the interface spin conductance as gs(T) = gs(293)(T/293)^3/2, which falls at low temperature. Both report the observation; [25] supports the attribution, [24] the observation.

**Alternatives.** The vanishing of the 1ω signal could also reflect magnon conductivity changes; this does not affect any later claim, because only the 2ω signal is used.

**Standard practice.** Adequate for a supporting remark.

**Strongest reading.** The absence of the electrical signal at 2 K is consistent with earlier reports; one of the two cited works attributes the low-temperature fall to the interface conductance.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c); C-008; C-009

### A-07: Cosine fit for A2w

**Check.** The fit in Fig. 1(c) follows the 2ω data closely over 0-360°; a single cosine plus offset is the standard symmetry for the thermal nonlocal signal with field rotated in plane. The fit uncertainty on A2ω is not given (P-3), and Fig. 3 error bars are not defined (Q-2).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-08: Tc of the two Nb wires

**Check.** Fig. 2(a) shows the YIG/Nb transition at about 6.6 K and the YIG/AlOx/Nb transition at about 8.8 K, a difference of about 2.2 K, matching "approximately 2 K". App. E gives Tc = 6.5 K for YIG/Nb, consistent with the plot. The cited literature values for 20 nm Nb [26,27] were not opened in this run, so that comparison is the paper's and is not checked here.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-09: Exchange field or disorder lowers Tc

**Check.** The claim is hedged ("may suggest", "may also contribute") and names both explanations; Fig. 2(a) shows the reduction. No measurement separates them, and the paper does not claim it does. As written, the claim is supported. The reference [28] (NbN/GdN multilayers) was not opened.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-10: Current densities

**Check.** Recomputed: 1.2 mA / (3 µm × 10 nm) = 1.2e-3 / 3e-14 m² = 4.0 × 10¹⁰ A/m²; 1 mA / (10 µm × 20 nm) = 1e-3 / 2e-13 m² = 5.0 × 10⁹ A/m²; App. C 1.5 mA gives 7.5 × 10⁹ A/m²; App. B 1 mA in Pt gives 3.33 × 10¹⁰ A/m²; App. D 1.347 mA gives 4.49 × 10¹⁰ A/m². All agree.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group A summary

- Verdicts: 7 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05, A-07, A-08, A-10
- Registry changes made in this phase: none
