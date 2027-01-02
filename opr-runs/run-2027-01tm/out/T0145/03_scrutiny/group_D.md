# Scrutiny, group D: Dirac analysis

### D-01: B_F linear in n2D

**Claim (verbatim).** "BF scales linearly with n2D , as expected for a single two-dimensional Fermi pocket." (p.9; Fig. 4(a))

**Internal evidence.** Vector data of Fig. 4(a), 31 films: log-slope 0.92 ± 0.06 below 2.5×10^12 cm^-2 and 0.73 ± 0.05 over all. From 3×10^12 to 1.2×10^13 cm^-2, B_F stays between 45 and 52 T. Where linear, B_F/n2D ≈ 14 T per 10^12 cm^-2, against h/2e = 20.7 for two equal surfaces.

**Literature.** None.

**Alternatives.** A bulk channel taking the extra charge; unresolved oscillations at high density.

**Standard practice.** State the range and fit (P-3). How B_F was obtained for films with no visible oscillation in Fig. 2(a) is not said.

**Strongest reading.** Below about 4×10^12 cm^-2 the oscillation frequency is roughly proportional to, and about 70 % of, the two-surface value implied by the Hall density.

**Defence pass (Phase 7).** p.10 attributes the excess Hall density to a bulk-parallel channel, which accounts for the saturation and the low slope; below about 2.5×10^12 cm^-2 the slope 0.92 ± 0.06 is consistent with linear. Neither the abstract nor the Conclusion rests on B_F ∝ n2D, so severity is Minor: the sentence needs its range stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Would settle it:** Raw traces and transforms for the high-density films.
- **Summary:** Roughly linear below about 4×10^12 cm^-2, flat near 50 T above it, with a slope below the two-surface value.

### D-02: √n scaling of mass and Fermi energy

**Claim (verbatim).** "Both meff and E − EDP follow a √n2D dependence, the defining signature of a linear (non-parabolic) Dirac dispersion" (p.9; Fig. 4(b),(d))

**Internal evidence.** Vector data of Fig. 4(b), 27 films: log-slope of m_eff against n2D is 0.19 ± 0.01 (0.22 ± 0.02 below 2.5×10^12). From 3.9×10^11 to 1.1×10^13 cm^-2 the mass doubles (0.043 to 0.086 m0); √n would give a factor 5.4. E − E_DP is not independent: it equals 2ℏeB_F/m_eff (reproduced to better than 1 %), with log-slope 0.55 over all films (B_F saturation offsetting the mass) and 0.73 below 2.5×10^12.

**Literature.** The √n mass law is the established test for massless carriers [C-002].

**Alternatives.** A dispersion with a finite band-edge mass or quadratic term: m² against n extrapolates to m(0) ≈ 0.04–0.05 m0 (assumes m² linear in n).

**Standard practice.** Fit m(n) and quote the exponent (P-18). Plotting against B_F instead of the Hall density, which removes any bulk carriers from the abscissa, still gives a mass exponent of only about 0.22–0.24.

**Strongest reading.** The cyclotron mass rises with density, as in a non-parabolic band, but not as a massless cone predicts.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4(b),(d); C-002
- **Would settle it:** A fit of m² against B_F with uncertainties, testing a zero intercept.
- **Summary:** The plotted mass grows as n^0.2, not n^0.5.

### D-03: Collapse onto Dirac Landau levels

**Claim (verbatim).** "The data from all samples collapse onto the Dirac LL curves (Eq. 1) for N = 1, 2, 3, 4 (dotted lines), demonstrating the √BN scaling characteristic of massless Dirac fermions" (p.10; Fig. 4(f); Abstract)

**Internal evidence.** The four dotted curves were read from the PDF vector paths (about 50–60 dots each). A power-law fit E ∝ B^p over 1–14 T gives p = 0.66 (N=1), 0.73, 0.74, 0.75 (N=4), not 0.5. Dividing each by √(2eℏNB) gives one common v_F(E) for all four: 3.2×10^5 m/s at 25 meV, 3.5 at 35, 3.9 at 50, 4.4 at 70, 4.8 at 90 meV. At N = 4 the curve is at 36 meV at 2 T and 94 meV at 7 T; Eq. (1) with constant 4.0×10^5 m/s gives 41 and 77 meV. The text and caption do not say that v_F depends on energy.

The points are also not an independent test. Each energy is E = ℏv_F k_F = 2ℏeB_F/m_eff with that film's own v_F, and plateau ν sits near B = 2B_F/ν, so E² ≈ ℏe v_F² ν B holds for any dispersion for which the same v_F is put back in. With one constant v_F the points would need values from 2.6 to 4.7×10^5 m/s. Taken one filling factor at a time, the points grow as B^0.89 (ν=3), B^0.75 (ν=5) and B^0.72 (ν=7), not B^0.5. For any single v_F from 3.5 to 4.3×10^5 m/s, fewer than half of the 58 points fall between the two curves assigned to their ν.

**Literature.** Eq. (1) is the standard massless Dirac spectrum, which has constant v_F.

**Alternatives.** The agreement of points and curves follows from drawing curves with the films' own velocity trend.

**Standard practice.** A LL fan or collapse test uses one v_F, or fits E(k) and shows it is linear (P-17).

**Strongest reading.** The plateau indices assigned are consistent with the oscillation frequencies. No collapse onto a √(BN) law with a single velocity is shown.

**Defence pass (Phase 7).** The authors could reply that the curves are semiclassical Landau levels of a dispersion whose velocity rises with energy, that odd-ν points fall between levels rather than on them, and that the points do so. That would support a curved, Dirac-like dispersion, not the claimed √(BN) law of massless fermions; the Fig. 4 caption says the curves are those expected for a linear dispersion, and with any one velocity the placement fails for most points. No narrower form of the collapse claim stands. The odd filling sequence is a separate claim (D-10).

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4(f) vector data; Eq. (1); Methods, p.13
- **Would settle it:** Redraw Fig. 4(f) with one constant v_F, or state the v_F(E) used and test E(k) for linearity independently.
- **Summary:** The dotted curves are not √B laws; they use an energy-dependent v_F, and the points are placed by an identity.

### D-04: ν = 3, 5, 7 between levels as two surfaces require

**Claim (verbatim).** "The observed plateaus ν = 3, 5, 7 fall between N = 1 and 2, N = 2 and 3, and N = 3 and 4, in quantitative agreement with the two-surface relation" (pp.10–11)

**Internal evidence.** Points do lie between the curves. With the energies built from B_F, a plateau at ν = 2N+1 falls midway between N and N+1 whenever νB = 2B_F. From the vector data νB/(2B_F) averages 1.18, 1.10 and 1.07 for ν = 3, 5, 7, with single films up to 1.47.

**Literature.** ν = ν_top + ν_bottom for half-integer surfaces is established [C-003].

**Alternatives.** The check would pass for any band with two equal pockets given this ν assignment.

**Standard practice.** An independent energy scale (gate, spectroscopy) would make it a test.

**Strongest reading.** Plateau fields agree with oscillation frequencies to about 10–20 % with two-fold degeneracy.

**Defence pass (Phase 7).** The points do sit in the stated intervals of the curves as drawn, and odd ν is independently supported (D-10). The quantitative agreement, however, depends on the energy-dependent curves of D-03.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Fig. 4(f); Methods, p.13
- **Would settle it:** A Landau-index fan with intercept for individual films.
- **Summary:** Placement follows from the ν assignment and the Onsager relation; νB/2B_F spans 0.94–1.47.

### D-05: Massless Dirac dispersion of both surfaces

**Claim (verbatim).** "providing evidence for the massless Dirac dispersion of the top and bottom surface states." (Abstract)

**Internal evidence.** Odd filling values and 2D angular dependence support two half-integer-shifted 2D channels. The mass law (D-02) and the velocity needed in Fig. 4(f) (D-03) show v_F changing from about 3.0 to 5.7×10^5 m/s across films.

**Literature.** β-Ag2Te is reported as a topological insulator with earlier quantized Hall data [C-005].

**Alternatives.** Two Dirac-like surfaces with strong curvature or a gap; no Berry-phase fan analysis is shown in the main text.

**Standard practice.** Landau-fan intercept and m ∝ √n (P-18).

**Strongest reading.** Transport is consistent with two Dirac-like surface channels whose effective velocity rises with density.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(b), 3, 4(b)
- **Would settle it:** Fan-diagram intercepts and a gate-controlled m(n) on one device.
- **Summary:** Odd filling and 2D response support two Dirac-like surfaces; a massless linear dispersion is not shown.

### D-06: Surface carriers only at lowest density

**Claim (verbatim).** "confirming that a single set of surface carriers governs both the low-field and the quantized transport and that residual bulk conduction is negligible." (pp.9–10; Fig. 4(e))

**Internal evidence.** Six ν = 1 points have n_QHE/n_Hall from 0.80 to 1.12 (mean 0.97), all at 2.6–3.9×10^11 cm^-2. The ν = 1 plateaus are several tesla wide (Fig. 2(b),(d)), and the rule that picks one field is not stated, so n_QHE = eB/h can move by tens of per cent. Films of only slightly higher density show ν ≥ 3 ratios from about 0.4 to 0.9.

**Literature.** None.

**Alternatives.** A parallel channel of order 20 % would fit inside the scatter.

**Standard practice.** Two-channel fit with uncertainty (P-3).

**Strongest reading.** In the ν = 1 films, bulk conduction is small; Rxx near zero shows no strongly conducting parallel path at high field.

**Defence pass (Phase 7).** The sentence is limited to the lowest-density films (p.10), where Rxx → 0 at ν = 1 (Fig. 2(c),(d)) and six densities agree on average to 3 % (Fig. 4(e)). The gap is a missing bound: "negligible" is shown to about 20 %. Every conclusion stands with that caveat, so severity is Minor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(b), 4(e)
- **Would settle it:** Stated plateau-field rule and quantitative limit on parallel conductance.
- **Summary:** ν = 1 densities agree within about 20 % for six points; no uncertainty or rule for the plateau field.

### D-07: Bulk channel at higher density

**Check.** Vector data give mean ratios 0.71, 0.68 and 0.68 for ν = 3, 5, 7. The deficit is also present in films near 4–7×10^11 cm^-2, not only at high density.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ratios average about 0.7.

### D-08: Threshold for Fermi level in the gap

**Claim (verbatim).** "This threshold coincides with the Fermi level being located within ∼ Eg /2 of the middle of the bulk gap, indicating that bulk conduction is effectively suppressed in this regime" (p.9)

**Internal evidence.** Fig. 4(d) gives E − E_DP of about 30–40 meV near 6×10^11 cm^-2.

**Literature.** E_g ≈ 80 meV is cited from calculations.

**Alternatives.** If the Dirac point lies away from mid-gap, the same energy can be inside or outside the bulk bands. The threshold could equally be the density at which ν = 1 falls below 14 T.

**Standard practice.** Temperature-activated transport or spectroscopy.

**Strongest reading.** The films that reach Rxx ≈ 0 have the smallest Fermi energies.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.9
- **Would settle it:** Location of the Dirac point relative to the band edges in these films.
- **Summary:** E − E_DP is measured from the Dirac point, whose position in the gap is not established.

### D-09: Quantum lifetime trend

**Claim (verbatim).** "τq increases monotonically with decreasing n2D , consistent with the progressive suppression of small-angle scattering" (pp.9–10; Fig. 4(c))

**Internal evidence.** τq goes from about 42 fs at 10^13 to about 100 fs near 1.4×10^12, then scatters between 95 and 110 fs down to 3.9×10^11.

**Literature.** None.

**Alternatives.** The high-density rise may partly reflect the bulk channel.

**Standard practice.** Uncertainties on τq.

**Strongest reading.** τq rises as n2D falls to about 10^12 and then saturates.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(c)
- **Would settle it:** Error bars on τq.
- **Summary:** τq rises at high density and is flat, with scatter, below about 10^12 cm^-2.

### D-10: Odd filling sequence and decoupled surfaces

**Check.** Oscillation minima in Fig. 3(b) are labelled 3 to 11 in steps of two and Fig. 2(b) shows no even plateau. ℏv_F/E_g = 1.055×10^-34 × 4×10^5/(0.08 × 1.602×10^-19) = 3.3 nm, well below 14 nm. A ν = 7 plateau is hard to see in Fig. 2(b).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Odd filling with two-fold periodicity and a thickness well above the decay length support it.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06
- Registry changes made in this phase: none
