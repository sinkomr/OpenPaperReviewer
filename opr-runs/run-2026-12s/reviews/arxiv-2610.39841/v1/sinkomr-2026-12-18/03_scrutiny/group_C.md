# Group C: FMR damping and crystalline quality

### C-01: Gilbert damping values

**Claim (verbatim).** "the fitted Gilbert damping constants are (2.4 ± 0.7) × 10⁻³ for annealed GGG(5)/Pt(1)/YIG(30) sample, (2.0 ± 0.2) × 10⁻³ for annealed YIG(30) sample, and (5.4 ± 0.4) × 10⁻² for annealed NiO(8)/YIG(30) sample." (Sec. 2, p. 8-9; Fig. 3c,d)

**Internal evidence.** I recomputed each α from the slope of the fit lines in Fig. 3c,d with α = slope × |γ| (slope in mT/GHz, |γ| in MHz/mT, divided by 1000, which follows from Eq. 2 with HWHM linewidths). YIG(30): linewidth 0.65 mT at 2 GHz to 1.65 mT at 16 GHz, slope 0.071 mT/GHz, α = 0.071 × 28.13/1000 = 2.0×10⁻³, equal to the paper's value. Pt-NP: fit line about 5.9 mT (2 GHz) to 7.1 mT (16 GHz), 0.086 mT/GHz, α = 0.086 × 27.81/1000 = 2.4×10⁻³, equal. NiO: fit line about 7.0 mT (2 GHz) to 34.5 mT (16 GHz), 1.96 mT/GHz, α = 1.96 × 27.7/1000 = 5.4×10⁻², equal (checked in Phase 7 on an enlarged panel; the first read took the data point at 2 GHz, about 9.7 mT, for the line). The 10 GHz linewidths in Fig. 3a (6.50, 1.04, 19.9 mT) lie on the fit lines. Uncertainties are given and are fit errors. The Pt-NP points do not follow a straight line at low frequency (7.1, 6.1, 5.7, 5.65 mT at 2-5 GHz, then rising), which is why that fit has 29% uncertainty; the quoted error is the fit error and does not include the model choice. The intercepts (Pt-NP 5.8 ± 0.3, YIG 0.53 ± 0.07, NiO 3.2 ± 1.5 mT) are in the figure only. Each value is from one film.

**Literature.** The method is the standard one in [28]-[30]; [28] (abstract, C-009) reports α = (6.15 ± 1.50)×10⁻⁵ for the best epitaxial YIG, so these films are about 30 times above that benchmark (not stated by the paper).

**Alternatives.** Extrinsic broadening (two-magnon scattering, inhomogeneity) enters the slope as well as the intercept; the same method is applied to all three samples.

**Standard practice.** Linewidth against frequency with an intercept, uncertainty and the fit range (P-23); done, apart from the low-frequency nonlinearity and single films.

**Strongest reading.** For these three single-layer films, α is as stated, to the stated fit uncertainty.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,c,d; C-009
- **Summary:** The α values follow from the plotted slopes, with fit errors given.

### C-02: Damping 22.5 times lower than on NiO and comparable to YIG on GGG

**Claim (verbatim).** "The YIG film epitaxially grown on the GGG/Pt-nanoparticles spacer exhibits a magnetic damping reduced by a factor of approximately 22.5 compared with that of YIG grown on NiO, while maintaining a damping level comparable to that of YIG epitaxially grown on GGG substrate directly." (Sec. 2, p. 9; Fig. 3)

**Internal evidence.** 5.4×10⁻² / 2.4×10⁻³ = 22.5, so the number follows from C-01. With the stated uncertainties (29% and 7%) the ratio is 22.5 ± 6.8 (1σ), about 16-29; "approximately 22.5" without an uncertainty over-states precision. "Comparable": 2.4 ± 0.7 against 2.0 ± 0.2 differ by 0.4 ± 0.73, half a standard deviation. On the other measures of quality the Pt-NP film is not equal to plain YIG: its 10 GHz linewidth is 6.50/1.04 = 6.2 times larger and its zero-frequency intercept 5.8/0.53 = 11 times larger (Fig. 3c). Those differences are in the inhomogeneous part, not the slope that defines α.

**Literature.** Not applicable beyond the method.

**Alternatives.** The ratio is to the paper's own NiO film, whose growth is not matched to published NiO junctions (F-03, C-03).

**Standard practice.** A ratio with its uncertainty (P-4); missing, minor.

**Strongest reading.** In these three films, α for YIG on GGG/Pt-NP is about 16-29 times lower than for YIG on NiO and indistinguishable from plain YIG on GGG at the quoted uncertainty, while its linewidth and inhomogeneous broadening are several times larger than plain YIG's.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d, p. 8-9
- **Summary:** The ratio and the agreement with plain YIG follow from the stated α values, but no uncertainty is given on the ratio.

### C-03: Superior crystalline quality and much lower damping than NiO-based junctions

**Claim (verbatim).** "Compared with nickel oxide-based magnon junctions, the coercivity-tuned top YIG layer in our structure exhibits superior crystalline quality and much lower magnetic damping." (Abstract, p. 2; Sec. 2, p. 9; Conclusion, p. 16)

**Internal evidence.** What the paper measured is damping on three single-layer films on a bare GGG substrate: GGG(5)/Pt(1)/YIG(30), YIG(30), NiO(8)/YIG(30) (C-01). None has the bottom YIG(40) layer under the spacer, so the T-YIG of the junction, which grows on B-YIG/GGG/Pt particles, is not what was measured. No FMR of a full junction is shown. Crystalline quality is shown for the Pt-NP stack only (HAADF, Fig. 1d,e); the NiO film has no structural characterisation, so "superior crystalline quality" against NiO rests on damping alone. The comparison is with the paper's own NiO(8)/YIG(30) film, annealed at 800 °C in air, not with any NiO junction.

**Literature.** [8] (C-001, opened) built its NiO junctions as YIG(100)/NiO(t)/YIG(60 nm) with an oxygen anneal, and reports by HRTEM that the T-YIG on polycrystalline NiO grows with a different orientation from B-YIG. That supports lower crystal quality of T-YIG on NiO in general. [8] reports no FMR damping of its T-YIG.

**Alternatives.** (1) The Pt-NP film differs from the junction's T-YIG in its substrate surface (B-YIG/GGG against bare GGG); (2) the NiO control may be unrepresentative of NiO junctions (thickness 8 nm, anneal); (3) lower damping on NiO-free films may be a property of the anneal.

**Standard practice.** FMR (or another dynamic measurement) on the structure the claim is about, with a structural measurement of each compared film (P-24, P-25, P-30). Neither is done.

**Strongest reading.** A 30 nm YIG film on a GGG/Pt-nanoparticle spacer on bare GGG has about 16-29 times lower damping than a 30 nm YIG film on 8 nm NiO prepared and annealed alongside it, and about the same as plain YIG. That the top layer of the junction has these properties, and that NiO junctions in general are worse, are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p. 8; C-001
- **Would settle it:** FMR on the full YIG(40)/GGG(5)/Pt(1)/YIG(30) stack (or on T-YIG grown on B-YIG/GGG/Pt-NP) next to a YIG/NiO/YIG junction made by the same protocol, with XRD rocking curves of both.
- **Summary:** Damping was measured on single-layer stand-ins; the junction's top layer and real NiO junctions were not measured.

### C-04: Gyromagnetic ratios agree with earlier values

**Check.** The three |γ| values (27.81 ± 0.04, 28.13 ± 0.02, 27.7 ± 0.2 MHz/mT) lie within 1.2% of 28.0 MHz/mT, the value for g = 2 (recalled constant). The 0.32 MHz/mT difference between the first two is more than seven times the combined fit error (0.045), so the stated errors cover only the fit and "excellent" is true at the percent level. [28] and [30] were not read for their γ values (the abstract of [28], C-009, gives none).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** All three γ values lie within about 1% of the free-electron value, though fit errors understate the spread.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate (4 claims)
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
