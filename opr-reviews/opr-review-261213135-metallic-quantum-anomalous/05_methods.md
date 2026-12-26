# Phase 5: Methods deep-dive

## Topic 1: Model, slab spectra and the layer-resolved Chern marker

**What the paper does.** Fu's spinless C4 TCI model (Eqs. (1)–(3)) with stated parameters; (001) and (010) slab spectra (Fig. 1(b)–(d)); top-bilayer orbital mass (Eq. (4)); scalar surface potentials; analytic surface solution (App. A); layer-resolved Chern marker on a 31 × 31 grid at EF = 0 (Eq. (7), Fig. 2(a)).

**What standard practice requires.** A stated model and parameters sufficient to reproduce; convergence of Berry-curvature sums with k-grid; a statement of how a gapless point at EF is handled; the local-marker formalism [C-009].

**Assessment.** Sound. The model description is complete enough to reimplement. The reviewer rewrote Eqs. (1)–(4) (Python/NumPy; slab Nz = 21; B_d coupled to A_{d+1} by t′z as implied by Eq. (A1); top cell d = 0) and obtained: pristine surface doublets at exactly ±1 at M̄; tuned slab top doublet split to −0.481/+0.509 and bottom doublet degenerate at −0.015; bulk gap open (min |E| ≈ 0.50); (010)-slab surface gap 0.21; layer marker C(0) = 0.832, total 1.0000 on 31 × 31 and 61 × 61 offset grids, bottom layers 0.000; totals 2, 1, 0, −1 for the four (mtop, mbottom) configurations of Fig. 3. These agree with Figs. 1(b)–(d), 1(c), 2(a) and 3(b). Gaps in reporting only: the slab thickness of Fig. 2(a) is not stated and differs visibly from Nz = 21 (axis to about 30); no convergence test or numerical total is given; Bianco–Resta [C-009] is not cited.

**Claims affected.** A-01, A-02, A-03, A-05, B-01, B-02, B-03, D-03 (all confirmed).

**What would close it.** State Nz for Fig. 2(a), the numerical Σl C(l), and a grid-convergence check.

## Topic 2: Green's-function LDOS, current density and the exponential fit

**What the paper does.** Ribbon periodic in y, Lx = 40, Lz = 30, E = 0.05, η = 0.02 (Eq. (8), Fig. 2(b)–(f)); strip integral Iy; exponential fit ξ = 7.3 to |jy(z)| on the side facet.

**What standard practice requires.** Fit window, uncertainty of fitted parameters, residuals, comparison with the alternative functional form when a claim contrasts the two [T-MODEL-FITTING §1, §4, §5, §7]; dependence on broadening η.

**Assessment.** Sound for the qualitative claims, with gaps in quantification: ξ has no uncertainty; the fit window appears only as a shaded band in the inset and excludes z = 0; no power-law fit is shown; the Iy plateau value (≈ 0.97–0.98 by eye) and its η dependence are not stated; the number of ky points is not stated. The semi-log inset is straight enough over the window to favour an exponential.

**Claims affected.** C-04, C-05 (Supported, Medium confidence).

**What would close it.** Quote ξ with an uncertainty and fit window, overlay a z^(−3/2) fit, and give Iy at the plateau for two values of η.

## Topic 3: Six-terminal transport, Büttiker probes and the tensor inversion

**What the paper does.** Six-terminal 240 × 80 × 11 Hall bar; physical leads γ = 1 and 0.3; virtual probes Σ = −iΓφ/2 on every second bottom site and the full height of both side facets; Γφ from 0.02 to 1; ρxx scaled by Weff/L with Weff = Ly + 2(Lz − 1) − 1; σ from Eq. (13) (Sec. IV, Fig. 4). Robustness to Lz, probe density and bottom-only probes (App. B), detuning and disorder (App. D).

**What standard practice requires.** The procedure follows [C-003] (same Weff and inversion) and [C-005]; Büttiker probes as a phenomenological dephasing model [59], [52] (records only, C-010, C-011). [C-003] shows that σxy converges to the chiral transmission as the number of probe rows across the width grows, for a geometry whose side surfaces are gapless.

**Assessment.** Sound as an application of an established protocol, with three gaps. (i) Sensitivity of σxy to Weff is not shown; because σxx and σxy are both of order e²/h at Γφ ≈ 1, a 20 % change of Weff moves σxy by about 15 % (Eq. (13)); in this paper the side facets are gapped for |E| ≲ 0.1, so the "conducting sheet" width is less clear-cut than in [C-003]. (ii) Γφ reaches values (Γφ/2 = 0.5) larger than the side gap (0.2) and than EF − EQBT at the lowest energies, so the probes themselves can supply conduction through broadened states; the low-energy σxx curves rise with Γφ (Fig. 4(c)). No control separates probe-induced from intrinsic σxx (D-13). (iii) The probe spacing L, the deviation of σxy from 1 at the largest Γφ, and σxx for the robustness runs (Figs. 5(d), 7) are not reported (D-12). The thickness, probe-density, bottom-only, detuning and disorder tests are a good set of robustness checks and are all consistent.

**Claims affected.** D-04, D-07 (Supported, Medium confidence), D-12 (Unsupported, Minor), D-13 (Partially Supported, Minor).

**What would close it.** σxy at Γφ = 1 for two Weff conventions; the six-terminal σxx for (+m, +m) under the same probes; σxx panels for Figs. 5(d) and 7; the value of L.

## Topic 4: Four-terminal transmission asymmetry as a chirality counter

**What the paper does.** 40 × 40 × 11 slab, wide-band leads γ = 1 on four side surfaces, ΔT = TI→II − TII→I (Eq. (12), Fig. 3); four mass configurations; Lz = 11, 15, 20 (Fig. 5(a)).

**What standard practice requires.** A null and sign-reversal control; independence of device size.

**Assessment.** Sound. The (+m, −m) null, the (−m, 0) sign reversal and the (+m, +m) doubling are exactly the controls needed (P-5), and they agree with the reviewer's independent Kubo totals. The plateau extends over the whole top gap (|E| ≲ 0.5), beyond the common gap where Eq. (9) applies; the paper does not discuss why, which is an interpretive gap, not a problem with the observation. Lead contact extent is shown only schematically.

**Claims affected.** D-01, D-02, D-03.

**What would close it.** A sentence on the side-metal-window plateau; lead geometry in the text.

## Topic 5: Finite size and hybridization

**What the paper does.** Transport slabs Lz = 11 (up to 20), compared with ξ = 7.3; App. B tests Lz = 11–20.

**What standard practice requires.** Show the result is unchanged when the separating distance grows several times beyond the decay length.

**Assessment.** Sound within the range tested; the largest Lz is about 2.7ξ, and the paper says overlap "may remain". Results flat over this range.

**Claims affected.** D-08.

**What would close it.** One point at Lz ≳ 4ξ (about 30).

## Topic 6: Data, code and reporting of numerical precision

**What the paper does.** No data or code availability statement. Quantized values are reported as "near-unity", "within numerical precision" or by figure.

**What standard practice requires.** Data and code, or a description precise enough to reimplement [core/availability]; numerical deviations for quantized quantities.

**Assessment.** Gap in availability; partly offset by a description complete enough that the reviewer could reproduce the static results (Topic 1). The transport geometry lacks a few parameters (L, lead extents) needed to reproduce Figs. 3–5 exactly.

**Claims affected.** none (no verdict rests on this alone).

**What would close it.** A repository with the scripts and the plotted data; numerical tables for the quantized values.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Code or reimplementable description | departs | Topics 1, 3, 6 (static part reimplementable; L and lead extents missing) |
| P-3 | Precision of quantized values | departs | B-01, C-04, C-09, D-02, D-04; Topic 6 |
| P-4 | Model-choice uncertainty carried into σxy | departs | D-04; Topic 3 |
| P-5 | Null control | complies | D-02, D-03; Topic 4 |
| P-6 | Alternatives tested by calculation | complies for hinge/Chern claims; departs for σxx origin | C-07, D-13 |
| P-7 | Independent lines of evidence | complies | E-01 |
| P-8 | Conclusions matched to results | complies | E-01, E-02, E-06 |
| P-9 | Processing steps described | complies, except L | Topic 3 |
| P-10 | Robustness to numerical parameters | complies for physical parameters; not enough detail to tell for k-grid and η | Topics 1–3 |
| P-11 | Same value everywhere | departs (Fig. 2(a) thickness; Fig. 1(b) colours) | A-02, B-01 |
| P-12 | Derived numbers recomputable | complies | A-07; App. A arithmetic checked |
| P-13 | Figures show what text says | departs for σxx in Figs. 5(d), 7 | D-12 |
| P-14 | Shown choices disclosed | complies | Figs. 4, 7 |
| P-15 | Disorder realizations stated | complies | D-11 |
| P-16 | Invariant nontrivial | complies (inferred from protected surface states; not computed) | A-01 |
| P-17 | Boundary state is topological | complies | A-03, A-08, A-09 |
| P-18 | Boundary versus background share | complies | D-01, D-02 |
| P-19 | QAH accuracy and dependence on T-breaking | complies in part (dependence on m shown; accuracy not stated) | D-02, D-03, D-04 |
| P-20 | Several contact pairs/geometries | complies (four- and six-terminal) | D-02, D-04 |
| P-21 | Exponential versus power law tested | departs (no power-law fit) | C-05 |
| P-22 | Fit window and residuals | departs | A-06, C-05 |
| P-23 | Uncertainty of ξ | departs | C-05 |
| P-24 | Marker convergence and gapless point | not enough detail to tell from the paper; reviewer's calculation shows convergence | B-01; Topic 1 |
| P-25 | Dephasing-probe regime | departs (Γφ/2 exceeds side gap and low-E Fermi energy; no control) | D-07, D-13; Topic 3 |
| P-26 | Sensitivity to geometric factor | departs | D-04; Topic 3 |
| P-27 | Finite-size hybridization controlled | complies within tested range (≤ 2.7ξ) | D-08; Topic 5 |

## Effect on verdicts

No verdict changed.
