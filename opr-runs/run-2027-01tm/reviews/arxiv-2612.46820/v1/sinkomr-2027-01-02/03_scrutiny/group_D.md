# Scrutiny: group D

### D-01: Decomposition into normal, anomalous and topological parts

**Claim (verbatim).** "Using this procedure, we determined the individual components ρ𝑁 𝑦𝑥 , ρ𝐴 𝑦𝑥 , and ρ𝑇 𝑦𝑥 at representative temperatures." (§III p.8)

**Internal evidence.** R0 and RS come from ρyx/M against H/M at 3–5 T; then ρT = ρyx − R0H − RS·4πM (Fig. 3b). This assumes one R0 and one RS hold for every field-induced spin configuration down to zero field. No uncertainties, demagnetization treatment or symmetrization are stated. The paper's own data strain the assumption (estimate): at 180 K, ρA/M ≈ 10.7/2.3 ≈ 4.7 µΩ cm per µB; at 50 K, ρyx/M ≈ 7.7/0.6 ≈ 13 (Figs. 1c, 2b), although ρxx² is smaller at 50 K. The protocol of Fig. 2b is not stated.

**Literature.** Cr-doped TbMn6Sn6 single crystals keep a finite anomalous Hall effect as the net magnetization is compensated, and the Hall sign changes with temperature as a result of compensation [C-001]: the anomalous Hall signal is not a fixed multiple of net M in this system. Subtracting a scaled M(H) is a known route to false topological signals when that proportionality fails [C-002].

**Alternatives.** An anomalous Hall conductivity that follows the Mn-sublattice orientation differently from net M (ferrimagnet, field-rotated moments), coexisting phases with different RS, or mismatched M and ρ demagnetization or history. None is excluded. The residual appears only while the field is still rotating the moments, where these would act.

**Standard practice.** A test that AHE ∝ M across the rotation, uncertainties on R0 and RS, and matched geometry (P-3, P-17, P-18). The alternative extraction (D-02) also subtracts a term proportional to M.

**Strongest reading.** The measured ρyx(H) departs from R0H + RS·4πM by up to about 1.6 µΩ cm. The split into components is a model, not a determination.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.8, Figs. 1c, 2b, 3b; C-001; C-002
- **Would settle it:** Angle- or field-resolved anomalous Hall response against sublattice moments (for example XMCD or field-dependent neutron moments), or a demonstration that no M-independent AHE arises during rotation.
- **Summary:** The subtraction is well defined, but its premise that the anomalous term follows net M is not shown and is at odds with compensation data for this system.

### D-02: Alternative extraction gives similar results

**Check.** Fig. S4 was not available. As described in ref. [27] and used in [C-004], that procedure interpolates the normal term smoothly but still takes the anomalous term as proportional to M, so it would not test the main assumption (P-7).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p.8; C-004
- **Would settle it:** Fig. S4, plus a variant that does not assume AHE ∝ M.
- **Summary:** The comparison is in the unavailable supplement.

### D-03: Sizable topological Hall effect

**Claim (verbatim).** "Near this intermediate phase region, the material hosts sizable topological Hall" (Abstract)

**Internal evidence.** Fig. 3c shows a residual of −1.3 to −1.6 µΩ cm at 170–190 K, vanishing above saturation (forced by the fit at high field). It is about a third of the anomalous term at 1 T (1.6 against 4.8, Fig. 3b). It is already −0.5 to −1.2 µΩ cm near 0.1 T.

**Literature.** Values of 1–2 µΩ cm occur in YMn6Sn6 and ErMn6Sn6 [C-007], [C-005]. The compensation data of [C-001] and the review of [C-002] show why a residual of this kind need not be topological.

**Alternatives.** Non-proportional anomalous Hall effect, phase coexistence, M–ρ mismatch (see D-01), against scalar spin chirality. The paper's neutron data do not decide (B-07).

**Standard practice.** Identification as topological Hall effect needs the anomalous term to be fixed independently of the assumption, or direct evidence of chirality (P-6, P-9, P-17).

**Strongest reading.** A sizable Hall anomaly, relative to an M-proportional model, exists in the 170–190 K data at fields below saturation. Its topological origin is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Fig. 3b,c; C-001; C-002
- **Would settle it:** Repeat the extraction with a sublattice-resolved anomalous term, or image or detect chirality in this crystal.
- **Summary:** A Hall residual is shown; that it is topological is not.

### D-04: Maximum of 1.60 µΩ cm near 180 K

**Check.** Fig. 3c reaches about −1.62 µΩ cm at 0.9 T and 180 K, against −1.40 at 170 K and −1.27 at 190 K. The Fig. 3d colour bar stops at 1.48 and is labelled Ω–cm instead of µΩ cm. No uncertainty is given, and the number is a residual of the D-01 model (P-3, P-13).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Fig. 3c,d
- **Would settle it:** Error bars from R0, RS and M, and a corrected colour bar.
- **Summary:** The number matches Fig. 3c as a model residual, without uncertainty.

### D-05: Comparable to YMn6Sn6 and ErMn6Sn6

**Check.** Maximum values of 2.0 µΩ cm for YMn6Sn6 [C-007] and 1.2 µΩ cm for ErMn6Sn6 [C-005] bracket 1.6. The paper does not mention that ref. [41] reports 19.1 µΩ cm for the sister compound TbCr2Mn4Sn6 [C-009].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-005; C-007
- **Summary:** The magnitude is of the same order as the reported values.

### D-06: THE confined to 165–200 K and 1.0–2.0 T

**Claim (verbatim).** "the THE is confined within a narrow temperature window of 165–200 K and magnetic fields between 1.0 and 2.0 T" (§III p.9)

**Internal evidence.** Fig. 3c has its extrema at about 0.25 T (170 K) and 0.9 T (180 K), below the stated lower bound, and is nonzero from about 0.05 T to 2.8 T (190 K). Fig. 3d shows values of about 0.5–0.9 µΩ cm at 200–215 K. Nothing below 165 K is shown in Fig. 3, so the lower temperature edge is the edge of the data. The text also ties the window to transitions "in Fig. 1(d)", which are in Fig. 1c.

**Literature.** None needed.

**Alternatives.** The map could include interpolation smearing above 200 K, since the temperatures entering it are not listed; the 0.25–0.9 T extrema in Fig. 3c are direct.

**Standard practice.** The window should match the plotted data, and absence below Tl should be shown (P-5, P-12).

**Strongest reading.** The residual is large between 170 and 190 K at fields below the saturation field, from near zero field upward, and persists with smaller size to higher temperature.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d
- **Would settle it:** Restate the window and show ρyx decomposition at 100–160 K.
- **Summary:** The paper's Fig. 3c,d show the residual well below 1.0 T and above 200 K.

### D-07: Syx field features mirror ρyx

**Check.** Figs. 3a and 4a show steps at matching fields with opposite sign, with similar temperature ordering.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read directly from the two figures.

### D-08: Opposite signs and the Mott relation

**Check.** The printed relation keeps only the dσyx/dE term. The measured Syx also contains −Sxx·σyx/σxx (to leading order, magnitude Sxx·ρyx/ρxx ≈ 5.8 µV/K × 9.3/222 ≈ 0.24 µV/K at 180 K), which is not small beside ST ≈ 0.44 µV/K [C-014]. The sign argument itself is offered as a possibility (P-19).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.9–10, Fig. 2a; C-014
- **Would settle it:** Give αyx = σyx·(Syx) decomposition with both tensor terms.
- **Summary:** The possibility stands, but the relation as printed omits a term of comparable size to the topological signal.

### D-09: Sizeable topological Nernst effect in a similar region

**Claim (verbatim).** "The corresponding contour map shown in Figure 4(d) reveals a sizeable TNE confined within a similar temperature–field phase region." (§III p.10)

**Internal evidence.** Fig. 4b,c gives ST up to about 0.44–0.47 µV/K at 170–180 K and 0.27 at 190 K, obtained "using the same fitting procedure" as for Hall, that is an anomalous term proportional to M. The map (Fig. 4d) keeps about 0.2 µV/K up to 220 K and saturates above 0.4 although its bar runs to 0.8. The Nernst datasets of Figs. 2b and 4 differ by about 1 µV/K at 180 K (C-05).

**Literature.** The anomalous Nernst coefficient is set by the energy derivative of the Hall conductivity and need not follow M with one constant [C-014]; the same caveat on M-scaling as for Hall applies [C-002].

**Alternatives.** Non-proportional anomalous Nernst response during moment rotation; gradient or offset errors of the size seen between Figs. 2b and 4.

**Standard practice.** Gradient calibration, uncertainties and a justification of SA ∝ M (P-3, P-4, P-17, P-19).

**Strongest reading.** Syx(H) departs from an M-proportional model by up to about 0.45 µV/K in the same fields as the Hall residual.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Figs. 2b, 4b–d; C-014; C-002
- **Would settle it:** Reconcile Figs. 2b and 4, then extract the anomalous term from measured σ and α tensors.
- **Summary:** A Nernst residual is shown; its topological identity is not, and the Nernst data disagree between figures.

### D-10: Common chirality-related origin

**Claim (verbatim).** "This correspondence supports a common chirality-related origin for the two topological transverse responses." (§III p.10)

**Internal evidence.** The two residuals occupy similar fields and temperatures (Figs. 3, 4).

**Literature.** The same subtraction of a scaled M(H) underlies both, which is a route to matching false signals [C-002].

**Alternatives.** Any departure of the anomalous transverse response from proportionality to M during moment rotation would appear in both the Hall and Nernst residuals. The agreement therefore does not separate chirality from that.

**Standard practice.** A test whose outcome differs between chirality and anomalous-response explanations (P-6, P-9).

**Strongest reading.** The two residuals are likely to share an origin; nothing shows it is chirality.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3d, 4d; C-002
- **Would settle it:** Independent evidence of chirality, such as polarized neutron or imaging under field.
- **Summary:** Correspondence between two residuals built the same way does not identify chirality.

### D-11: 130 K anomaly is noise

**Check.** The step in Fig. 2b near 125–135 K spans several smooth points and is not like point-to-point noise; no repeat measurement is shown (P-16).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** A repeat temperature sweep through 110–150 K.
- **Summary:** No repeat sweep shows that the step is noise.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03, D-06, D-09
- Registry changes made in this phase: none
