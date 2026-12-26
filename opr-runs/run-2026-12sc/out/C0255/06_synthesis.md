# Review of "Current - voltage characteristics in magnetic field for layered superconductor with intrinsic pinning of Josephson vortices"

| | |
|---|---|
| Paper | arXiv:2609.16277v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports current-voltage curves measured on the transverse contacts of one Nd2-xCexCuO4 film (x = 0.145) whose c-axis lies across the Hall bar, with the field in the CuO2 planes, at 1.7 and 4.2 K. It concludes that Josephson vortices are intrinsically pinned, that their depinning current falls exponentially with field, and that creep turns into flux flow. The raw observation stands: no measurable voltage up to about 3 T (4.2 K) and 4.5 T (1.7 K), at all currents used, then a steep rise. The interpretation does not. The most important reason is that, for vortices moving along c, the electric field lies mainly along the current, as the paper's own theory section says, while only the voltage along c is reported; it senses that motion indirectly at best. Separately, the quantity called the depinning current is not a threshold: the paper's Fig. 4 shows resistance at currents far below it.

**In plain language.** A thin superconducting film was placed in a magnetic field and the voltage across it was recorded. A voltage appears above a certain field, and that observation is solid. The paper's explanation, that tiny whirlpools of current are breaking free from the crystal's layers, is not shown by these measurements, partly because the reported wires are not the ones that would pick up that motion directly.

## 2. What the paper establishes

- A film of the stated composition and orientation was measured in this geometry (A-01).
- At 1.7 K and below 5 T no voltage is resolved in the I-V curves (B-01). The onset is near 3 T at 4.2 K and 4.5 T at 1.7 K (C-01), followed by a steep rise and saturation or a bend (C-03).
- The onset field does not measurably depend on current over the range used, to the 0.5 T grid (D-01).
- The odd-in-field signal is negative above the onset (C-11).
- Prior work did report an exponential field dependence of the c-axis critical current in Bi2212 (B-06), and the crossover-field arithmetic is right (D-03).
- Field and current reversal were used to separate even and odd parts, and raw I-V curves are shown.

## 3. Main problems

### 3.1 Critical

#### I-1: The reported voltage is not the direct signature of the claimed motion (C-02, D-05, C-08, A-06)

In Fig. 1 the current is along x (in the planes), the field along z (in the planes), and c and the measured voltage Uy are along y. Vortices driven across the planes move along y, and E = B × v then points mainly along x. Sec. 2 of the paper states this: motion along the Lorentz force gives E parallel to j. A voltage along y needs a velocity component along x. It can accompany depinning through the Hall angle, which is how the paper (Sec. 4) reads the odd part and how the group's earlier work [C-003] reads it, but it is a secondary component of unknown size, and motion along the planes, without any intrinsic barrier, gives it too. The even-in-B part of Uy, which carries R(B) and the main fit, is attributed to anisotropy "as can be shown", with no derivation. Aligned axes would give no even transverse term; a tilt of the current by about 1° could, with ρc/ρab ≈ 400, make it large, but no tilt is reported. No Ux data are shown, and there is no angle dependence to show that the onset belongs to B parallel to the planes. A resistive transition of another origin is not excluded. To resolve: measure Ux on the same bar against field, temperature and angle about the planes.

#### I-2: The "critical depinning current" is not a threshold (B-03, B-04)

At 1.7 K and 0.75 µA, Fig. 4 gives R = 5.3, 17.7 and 33.7 Ω at 5.5, 6 and 6.5 T. Fig. 3b gives jc = 57.8, 25.8 and 20.7 µA at those fields. There is therefore voltage at currents 28 to 77 times below jc, and at 6 T the resistance changes only by a factor 1.4 between 0.75 and 190 µA. The exponential law is then a fit to an unexplained current scale, over 3 points (1.7 K, which curve on a log plot and are matched as well by a power law) and 4 points (4.2 K, which do follow an exponential closely), under one decade, levelling off near 18-20 µA above 6 T. The four 4.2 K values are 8, 4, 2 and 1 times the current spacing of about 19.3 µA seen in Fig. 3a; how jc was extracted is not stated. To resolve: fine-grid I-V curves with a stated voltage criterion.

#### I-3: A current-independent onset does not show a field-driven lattice mechanism (D-02)

The conclusions say that the independence of Bc from current is possible only if the field changes the coupling between vortices. An ordinary thermally activated resistive transition can give the same independence without it, and the paper's own creep formula, Eq. (4), does not contain the current. To resolve: exclude the ordinary resistive transition by temperature and angle dependence.

### 3.2 Major

#### I-4: Field alignment is not demonstrated (A-02)

Intrinsic pinning is very angle sensitive (about 1° in YBa2Cu3O7 [C-005], a different compound). No alignment accuracy, mosaic spread or angle sweep is given; a 2° tilt at 9 T puts 0.31 T along c.

#### I-5: The exponential is compared with a different geometry (B-05)

The cited exponential is for current along c, with vortices moving along the planes and B0 about 2 T [C-004]. The paper finds 0.5-0.7 T for current in the planes. The paper's Introduction itself says those studies show no intrinsic pinning.

#### I-6: The creep-to-flux-flow analysis is weakly supported (C-05, C-06, C-10)

The crossover is defined by an activation energy of the order of kT. The paper's own fit gives U/kT = 2.4 at the quoted Bf = 6.5 T and 1 at 7.9 T, so the definition does not fix the value; the quoted fields are knees read by eye, and for RH at 1.7 K the quoted 9 T is the last field measured, with no knee. The R fit follows 4.5-6.5 T, but the RH fit misses 6.5 T by a factor of about 3. The flux-flow line takes Rn from the 9 T point with Bc2 = 9 T, whereas parallel critical fields reported for related electron-doped cuprates are far higher [C-001, C-002] (not measured for this film, whose Tc per ref. [28] is about 10.7 K [C-003]).

#### I-7: The size of the Hall signal contradicts a simple carrier reading (C-12)

B/(ne d) with n = 6.25e21 cm^-3 [C-003] and d = 520 nm is 0.017 Ω at 9 T; Fig. 5 shows 16-32 Ω. The group's earlier interlayer Hall resistivity for this composition is at most about 0.02 mΩ·cm, against 1.6 mΩ·cm implied here, and that paper treats the mixed-state sign as partly a vortex effect, so sign agreement does not identify the carriers. Incoherent c-axis transport could modify the simple estimate, so confidence is Medium.

#### I-8: Fiske steps are not shown (B-09)

No voltage is compared with any prediction and the bias current is in the planes, not through the junctions. Under an assumed mode velocity of 3e5 m/s, Eq. (1) gives about 1.6 mV per junction at 9 T, while the film has about 1.3e6 junctions in series and shows 20-30 mV in total.

#### I-9: The density argument for depinning is unsupported (D-04)

At 5 T the in-plane vortex spacing is about 690 nm against a Josephson length of about 11 nm: a dilute lattice by the paper's own criterion.

## 4. Minor and cosmetic points

- jc at 5 T is given as 580 µA in the text; Fig. 3b shows about 200 µA (B-02).
- "About 60 %" even part holds at 4.2 K, 9 T; at 1.7 K it is 70-90 % (A-05).
- Bc1 = 0.07 T has no source (A-03); the Ux sensitivity comparison shows no data (A-04).
- The 0.6 mA "main resistive branch" is the end of the current range, with current in the planes (B-07).
- Structure in Fig. 2 is not shown to repeat (B-08).
- The remark that the exponential jc(B) extrapolates to zero near Bf has no defined meaning, since an exponential has no zero (C-07).
- Fit exponents lack uncertainties (C-09); at 1.7 K, |RH| is not monotonic between 6 and 9 T (C-13).
- Ref. [9] is a review of phase slip in narrow channels (A-07); ref. [15]'s preprint has no creep-to-flux-flow result (C-04).
- Fig. 4's caption says longitudinal resistance although it is taken from the transverse contacts; j is used for a current in amperes; Fig. 5 lists 6.8e-7 A, absent from Fig. 4.
- Ref. [6] is dated 1991 (record: 1992 [C-016]); the DOI of ref. [13] is truncated.
- At 4.2 K the saturation resistance varies by a factor 2.5 with current, without comment.

## 6. References

Refs. [10], [14] and [30] support their use in whole or part. Refs. [3], [17], [18] support the narrower statement that these effects occur with current along c. Ref. [9] does not support its use. Ref. [28] discusses this geometry but its Hall values differ greatly in size. Refs. [2], [22] and [23] could not be read; ref. [15] was read only as a preprint.

## 7. Methods

Sound: routine film growth and Hall-bar patterning; field and current reversal; raw I-V curves shown. Gaps: the reported voltage channel is only an indirect probe of the claimed motion; no Tc, R(T) or alignment data; no jc criterion or uncertainties; fits without ranges or temperature test; one film; no data statement.

## 8. What would settle the open questions

The first three would resolve the Critical findings.

1. Ux(j, B, T) on the same bar, with contact-swapped Uy.
2. Angle dependence about B parallel to ab.
3. Fine current-grid I-V curves near onset with a stated noise floor and jc criterion.
4. R(T) at fixed fields (Arrhenius), and Tc of this film.
5. Normal-state Hall coefficient above Tc and a reconciliation with ref. [28].
6. Repeated sweeps and step-voltage analysis for the resonance claim.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: jc marks the start of vortex motion | contradicted |
| B-04: exponential depinning current jc(B) | not established |
| C-01: zero voltage up to Bc | established |
| C-02: onset is motion of the vortex lattice under the Lorentz force | not established |
| C-08: creep then flux flow | not established |
| D-01: Bc independent of current | established |
| D-02: only a field-driven coupling change explains it | not established |
| D-05: confirmation of intrinsic pinning | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | we fabricated Nd2-xCexCuO4/SrTiO3 (x = 0.145, optimally doped region) epitaxial … | 1 | Supported | none | Medium |
| A-02 | The external magnetic field in our experiment was directed parallel … | 2 | Partially Supported | Major | Medium |
| A-03 | as B increases (at B>Bc1 = 0.07 T), a system … | 1 | Unsupported | Minor | Medium |
| A-04 | it has been empirically established that this method is more … | 2 | Unsupported | Minor | High |
| A-05 | the contribution to Uy(j, B) from the magnetoresistance (symmetrical with … | 1 | Partially Supported | Minor | High |
| A-06 | which, as can be shown, is due to the strong … | 2 | Partially Supported | Major | Medium |
| A-07 | The theory of intrinsic pinning for Josephson vortices in a … | 1 | Partially Supported | Minor | Medium |
| B-01 | at T = 1.7 K in magnetic fields B < … | 1 | Supported | none | Medium |
| B-02 | In magnetic field B = 5 T, the critical current … | 1 | Contradicted | Minor | High |
| B-03 | The finite voltage, corresponding to the transition to a resistive … | 2 | Contradicted | Critical | High |
| B-04 | An exponential dependence of critical depinning current jc(B) for Josephson … | 2 | Unsupported | Critical | High |
| B-05 | jc(B) changes as exp(−B⁄B0) with B0 in the range of … | 2 | Unsupported | Major | High |
| B-06 | In [2. 3], in Bi2Sr2CaCu2Ox structures, an exponential dependence Ic(B) … | 1 | Supported | none | Medium |
| B-07 | we see a tendency toward a transition to the main … | 2 | Unsupported | Minor | Medium |
| B-08 | In the flux-flow regime, a series of current maxima (steps) … | 2 | Partially Supported | Minor | Medium |
| B-09 | Our observation of a series of current maxima in the … | 3 | Unsupported | Major | Medium |
| C-01 | at T = 4.2 K the sample is in the … | 1 | Supported | none | High |
| C-02 | The emergence of a resistive state at B > Bc … | 3 | Unsupported | Critical | Medium |
| C-03 | our system exhibits a sharp increase in resistance R(B), followed … | 1 | Supported | none | High |
| C-04 | The relationships of such kind have been repeatedly observed at … | 1 | Partially Supported | Minor | Medium |
| C-05 | Fig. 6, we see an adequate description of our experimental … | 2 | Partially Supported | Major | High |
| C-06 | Bf = 6.5 Т for R (B) at 1.7 K. … | 2 | Partially Supported | Major | Medium |
| C-07 | an extrapolation of exponential dependence of jc (B) to zero … | 2 | Unsupported | Minor | Medium |
| C-08 | With increasing external magnetic field after the depinning by a … | 2 | Unsupported | Critical | High |
| C-09 | The best fit of the experimental dependences under the conditions … | 2 | Partially Supported | Minor | High |
| C-10 | The behavior of R (B) at B > Bf = … | 2 | Unsupported | Major | Medium |
| C-11 | after depinning, at B > Bc, the sign of the … | 1 | Supported | none | High |
| C-12 | in accordance with the sign of the carriers in the … | 2 | Unsupported | Major | Medium |
| C-13 | In a narrow range of magnetic fields, Bc < B … | 1 | Partially Supported | Minor | High |
| D-01 | the depinning field, Bc, is independent on the transport current, … | 2 | Supported | none | Medium |
| D-02 | which is possible only with a strong influence of the … | 3 | Unsupported | Critical | High |
| D-03 | we find Bcr ≈ 50 Т for our system (γ … | 1 | Supported | none | Medium |
| D-04 | we see empirically that already at Bc ≈ 0.1 Bcr … | 3 | Unsupported | Major | High |
| D-05 | for electron-doped HTSC Nd2-xCexCuO4, experimental confirmation of the theoretically predicted … | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Li, F. F. Balakirev, R. L. Greene, Upper critical field of electron-doped Pr2-xCexCuO4- (arXiv:0707.0523) | full_text | confirmed |
| C-002 | Y. Wang, H. Gao, Anisotropic magnetotransport of superconducting and normal state in an el (arXiv:1102.5621) | full_text | confirmed |
| C-003 | O.E. Petukhova, M.R. Popov, A.S. Klepikova, N.G. Shelushinina, A.A. Ivanov, T.B. Charikova (doi:10.1016/j.physc.2020.1353738) | full_text | confirmed |
| C-004 | A. Yurgens, D. Winkler, T. Claeson, G. Yang, I.F.G. Parker, C.E. Gough, Bi2Sr2CaCu2O8+δ in (doi:10.1103/PhysRevB.59.7196) | abstract | confirmed |
| C-005 | W. K. Kwok et al., Direct observation of intrinsic pinning by layered structure in single- (doi:10.1103/PhysRevLett.67.390) | abstract | confirmed |
| C-006 | B.I. Ivlev, N.B. Kopnin, Theory of current states in narrow superconducting channels, Sov. (doi:10.1070/PU1984v027n03ABEH004037) | abstract | confirmed |
| C-007 | N. Zhou, Y. Sun et al., Intrinsic pinning of FeSe1-xSx single crystals probed by torque ma (doi:10.1016/j.mtphys.2023.101195) | full_text | confirmed |
| C-008 | M. J. Qin, X. L. Wang, H. K. Liu, S. X. Dou, Dependence of the flux creep activation energ (arXiv:cond-mat/0104112) | full_text | confirmed |
| C-009 | A. E. Koshelev, M. J. W. Dodgson, Josephson vortex lattice in layered superconductors, J.  (doi:10.1134/S1063776113110125) | full_text | confirmed |
| C-010 | B. I. Ivlev, Yu. N. Ovchinnikov, R. S. Thompson, Quantum flux creep in layered high-Tc sup (doi:10.1103/PhysRevB.44.7023) | abstract | confirmed |
| C-011 | V.M. Krasnov, N. Mros, A. Yurgens, D. Winkler, Fiske steps in intrinsic Bi2Sr2CaCu2O8+x st (doi:10.1103/PhysRevB.59.8463) | abstract | confirmed |
| C-012 | S. M. Kim et al., Fiske steps studied by flux-flow resistance oscillation in a narrow stac (doi:10.1103/PhysRevB.72.140504) | full_text | confirmed |
| C-013 | Y. Yeshurun, A. P. Malozemoff, Giant Flux Creep and Irreversibility in an Y-Ba-Cu-O Crysta (doi:10.1103/PhysRevLett.60.2202) | abstract | confirmed |
| C-014 | Yu.I. Latyshev, A.F. Volkov, Flux creep and peak effect in Bi2Sr2CaCu2Ox single crystals u (doi:10.1016/0921-4534(91)90454-7) | none | unverified |
| C-015 | A.P. Malozemoff et al., Springer Ser. Solid-State Sci. 89, 349 (1989) [ref. 22] | metadata | unverified |
| C-016 | R. Kleiner et al., Phys. Rev. Lett. 68, 2394 (1992) [ref. 6] (doi:10.1103/PhysRevLett.68.2394) | abstract | confirmed |
| C-017 | M.R. Popov et al., Mater. Res. Express 6, 096005 (2019) [ref. 20] (doi:10.1088/2053-1591/ab32c8) | abstract | confirmed |
| C-018 | B. Batlogg et al., Springer Ser. Solid-State Sci. 89, 368 (1989) [ref. 23] | metadata | unverified |

## Appendix C: Limits of this review

- Refs. [2], [22] and [23] not read; refs. [3], [6], [9], [10], [14], [17], [20], [21] read as abstracts; refs. [15], [18], [28], [30] read as preprints, not the published versions. The comparison of Hall sizes with ref. [28] rests on its preprint.
- No raw data are available. Plot values were read from the embedded images (about ±3 % for Fig. 3b, ±0.5 Ω for Fig. 4).
- Ref. [28] may describe a different film from the one measured here.
- The Fiske estimate assumes a mode velocity that is not measured.
