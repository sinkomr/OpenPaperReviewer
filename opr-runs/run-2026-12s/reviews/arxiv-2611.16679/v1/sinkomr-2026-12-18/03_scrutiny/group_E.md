# Group E: Defect bound state quasiparticle interference (DBS-QPI)

What the cited method is (C-002, C-003, opened in full): the phase-referenced Fourier transform (PRFT) compares the phase of the Fourier transform of g(r,E) at −E with that at +E. In the LiFeAs demonstration the sign test is applied to a specific scattering channel (inter-band h-e), the result is compared with a simulation for each combination of order parameter (s±, s++) and defect (nonmagnetic, magnetic) using a five-orbital band structure, and a channel that keeps its sign (intra-band h3-h3 for a nonmagnetic defect) serves as an internal control. The cited papers state that for a magnetic defect "the qh3−h3 features dominates the signal and changes sign between EB2 and −EB2" [C-002] and that "simply comparing the absolute value, |g̃(q, ±EB1)|, is not adequate" [C-003].

### E-01: Eqs. (1)-(3) and the π phase-shift statement

**Claim (verbatim).** "If there is a sign change between the initial and final state, the phase shift would be … hence inducing a negative value since cos(…) = −1." (p. 11)

**Internal evidence.** Eqs. (1)-(2) coincide with the PRFT of the cited method [C-002]: g_pr(q,+E) = |g(q,+E)| by construction, so only −E carries sign information; the common phase factor from the origin cancels. The statement that a sign change "between the initial and final state" gives a negative value is the idealised single-scattering picture. In the cited papers the sign of g_pr(q,−E) depends on the channel and on the defect: for LiFeAs with s± and a nonmagnetic defect the inter-band signal inverts and the intra-band signal at E_B2 keeps its sign; for a magnetic defect (s± or s++) the intra-band signal inverts [C-002, C-003]. The paper's Methods and Results do not state the channel or the defect dependence.

**Literature.** C-002, C-003 as above; C-008 (an application to FeTe0.55Se0.45) integrates the q2 and q3 channels separately and finds negative values for one and positive for the other, with an s++ simulation as a control [C-008].

**Alternatives.** Not applicable to the formula; applies to its use (E-05).

**Standard practice.** Channel-resolved integration and simulation or control (P-28, P-29).

**Strongest reading.** For a nonmagnetic defect and an inter-band channel connecting regions of opposite gap sign, g_pr(q,−E_B) is negative at the bound-state energy; the sign alone is not the same statement for every channel or defect type.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: p. 11, Eqs. 1-3; C-002; C-003
- **Would settle it:** a simulation of g_pr for the FeSe/STO band structure and an Fe-site defect, with s++, s± and nodeless d, for each channel
- **Summary:** The rule "sign change gives a negative value" is a true conditional for the inter-band channel with a nonmagnetic defect; its use is judged in E-05.
- **Phase 7 note:** severity lowered from Major to Minor. The sentence is a conditional ("If there is a sign change between the initial and final state", p. 11) that restates the cited method, and the method is introduced for "nonmagnetic impurity bound-state energies" (p. 8); the objection concerns the converse inference from a negative signal to a sign change, which is judged under E-05 (Major), so every conclusion stands as written once the caveat is added.

### E-02: Predicted pair of peaks at ±E_B

**Claim (verbatim).** "a pair of positive and negative peaks are expected to appear in gpr (q,+E) and gpr (q,−E), respectively, at energies near the nonmagnetic impurity bound-state energies ±EB" (p. 8)

**Check.** The cited papers show peaks of the integrated inter-band signal at ±E_B1 with opposite signs for s± and a nonmagnetic defect (Fig. 2e of C-002), and the same for experiment on LiFeAs (Fig. 3e of C-002). The "positive" member is positive by Eq. (1) for any state (|g| ≥ 0), so the informative member is the negative peak at −E_B. The restriction to the inter-band region and to a specific simulation is not carried over.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-003; paper: Eq. 1
- **Summary:** The cited work predicts the pair for the inter-band channel in a simulated s± state; the positive peak carries no sign information.

### E-03: Fig. 5e-h

**Check.** Fig. 5e-f: g_pr(q,±4.4 meV...) positive (colour bar 0-0.23 and 0-0.37), as required by Eq. (1), so "as expected" is a property of the definition. Fig. 5g: the negative region (colour bar −0.62 to 1) is a horizontal band along q_x between the two circles, and the central part of the inner circle is positive; along q_y the annulus is near zero. Fig. 5h (−10.4 meV): mixed signs with small negative values (−0.08). "Overwhelmingly negative" holds for the q_x band and for the integrated sign, not for the whole annulus. The map is not four-fold symmetric and the text does not say whether it was symmetrised (Fig. 4 was).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e-h
- **Would settle it:** the maps with the symmetrisation stated and the noise floor shown
- **Summary:** The negative region is a band along q_x, not the whole annulus.

### E-04: Positive and negative peaks at ±4.4 meV

**Check.** The 300 dpi crop of Fig. 5i gives a minimum of about −15 a.u. at −4.4 meV and a maximum of about +8.5 a.u. at +4.4 meV (±0.5 a.u., ±0.2 meV); the signal is positive at all positive energies, negative between about −9 and −1.5 meV. This is what the text says. The positive peak is the integral of |g(q,+E)| (Eq. 1), i.e. an intensity peak at the bound-state energy, and carries no sign information. No uncertainty or noise level is shown on Fig. 5i.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5i (300 dpi crop)
- **Summary:** The peaks at ±4.4 meV are in Fig. 5i; the positive one is guaranteed by the definition.

### E-05: Indicating a sign-changing pairing parameter

**Claim (verbatim).** "a positive and negative peak is seen at + and − 4.4 meV, energy positions of the impurity-induced bound states, indicating a sign changing pairing parameter" (pp. 8-9)

**Internal evidence.** One defect in the main text (S16-S17 add two, missing). Four points bear on what Fig. 5 shows.

1. *Channel.* The integration annulus is 0.24π/a to 0.64π/a. Taking a as the Se-Se lattice constant, about 3.9 Å (stated in ref. 21 as a0 ≈ 0.39 nm, C-006; the paper's p. 8 says a is the Fe-Fe bond length, about 2.8 Å), π/a is 0.81 Å⁻¹ (or 1.14 Å⁻¹), so the annulus is 0.19-0.52 Å⁻¹ (or 0.27-0.73 Å⁻¹). In Fig. 4f, taking the bright point-like spots as the Se-lattice Bragg peaks at 2π/a ≈ 1.6 Å⁻¹ (an assumption: the FFT axes carry no scale), the arrows q2 and q3 are about 178 and 244 px long at 180 px per 2π/a, i.e. about 1.6 and 2.2 Å⁻¹ (±0.15 Å⁻¹), whereas the central ring (q1) has its intensity maximum at about 50 px and its outer edge at about 58 px, i.e. about 0.45-0.5 Å⁻¹ (Phase 7 radial profile; the Bragg spots form a square grid with axis spacing 182 px and diagonal spacing 255 px, ratio 1.4, which supports their reading as lattice peaks). The annulus therefore covers the central ring (q1 and low-q features) and not the q2 and q3 features, contrary to E-06's statement that large-q inter-pocket scattering is covered. The paper's own geometry (Fig. 4e: q3 is the Brillouin-zone side and q2 is 1/√2 of it) puts q2 and q3 at about 0.7 and 1.0 of the zone side, against at most 0.12-0.32 of it for the annulus (the upper figure if a is the lattice constant of that zone; smaller for a = a_Se), so this part does not depend on the Bragg-peak assumption; the measured arrow lengths in Fig. 4f (ratio 1.4, ending on the axis and diagonal spots) are consistent with that geometry if the zone side is the Fe-lattice reciprocal vector, 2.3 Å⁻¹. The authors' possible reply is the picture of Fig. 5j-k, in which each M pocket carries two overlapping pockets of opposite sign: scattering between those lies at q below about 2k_F, inside the annulus. The text does not make that argument, and by the cited method the signal of such low-q scattering still has to be simulated, because intra-band and magnetic-defect channels can also be negative [C-002, C-003]. By the cited method the inter-band channel is the one that carries the sign-change signature; intra-band channels either keep their sign (nonmagnetic) or invert (magnetic defect) [C-002, C-003].
2. *Bound-state profile.* At −4.4 meV the state is a compact blob at the vacancy (about 4 Å × 7 Å, Fig. 2b, 5c), and at +4.4 meV it has four lobes about a dark centre (Fig. 2c). The Fourier transform of a centred blob is real and positive at small q; that of four lobes at (±5, ±4.7) Å is about cos(5 Å·q_x)cos(4.7 Å·q_y) times an envelope, which is negative for q_x above about 0.31 Å⁻¹ at small q_y. The product of the two real parts is then negative for q_x above about 0.31 Å⁻¹ (and, by the same cosine in q_y, above about 0.33 Å⁻¹ along q_y). This is a rough, assumption-dependent estimate: a Phase 7 recomputation with Gaussian lobes gave a net negative annulus integral for a = a_Fe and for lobe distances 15% or more above the nominal values, but a net positive one for a = a_Se at the nominal distances (negative over about half of the annulus area), and using the Fig. 2b-c images themselves as input gave a negative product over about 70% of the a = a_Se annulus. The sign of the integral therefore depends on the lobe positions and on which lattice constant defines the annulus within the stated reading uncertainty. What the estimate does show is that a negative phase-referenced signal can arise from the e-h asymmetry of the real-space profiles alone, with no appeal to Fermi-surface scattering, so Fig. 5 is not shown to be independent of Fig. 2 (P-12); it does not show that Fig. 5g is explained by it. The restriction of the negative region of Fig. 5g to a band along q_x is not reproduced by a four-lobe model, and presumably reflects the left-right crescent pattern of Fig. 5b. Chi et al. say the DBS-QPI features come from extended bound states "delocalized in r-space" with "momentum distribution ... wider due to their confinement" [C-002]; a state about 0.5 nm across is at the limit of that picture.
3. *Control.* No analysis is shown of a defect or an energy where no sign change is expected, or of a mock map (P-29). Chi et al. and Chen et al. use channel-resolved integration and a simulated s++ control [C-002, C-008]; Gu et al. add a second impurity as a control [C-010]. The S15 check is only on the area.
4. *Defect type.* The sign is predicted for a nonmagnetic defect; for a magnetic defect the intra-band signal inverts [C-002, C-003]. The defect's character rests on B-06.

**Literature.** C-002, C-003, C-008, C-010 as above; C-010 reports consistency with a nonmagnetic impurity in s± with a field-independence test and a control impurity.

**Alternatives.** (a) The negative region is, at least in part, set by the real-space e-h asymmetry of the bound state itself (point 2; shown to be possible, not shown to be the whole effect). (b) A magnetic defect with an intra-band inversion (point 4). (c) A sign-preserving state with a resonant scatterer. Nothing in the paper excludes (a) or (c).

**Standard practice.** Channel-resolved integration, a calculation or simulation for each pairing state, and a control (P-28, P-29), as in the cited method.

**Strongest reading.** At the type A defect shown, the phase-referenced signal at −4.4 meV is negative over a band along q_x at small q while that at +4.4 meV is positive by definition; this is the pattern expected for an inter-band sign-reversal scattering with a nonmagnetic defect, but it is also a pattern that the measured e-h asymmetry of the bound-state profile can give by itself, and no analysis separates them.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 5g, i, Fig. 4f, Fig. 2b-c, p. 9; C-002; C-003; C-008; C-010
- **Would settle it:** a simulation of g_pr for the Fe vacancy on the FeSe/STO band structure for each pairing state, with the signal resolved by q-channel, and a control analysis on a defect or energy without a sign change
- **Summary:** The negative peak at −4.4 meV exists, but its q-region is low-q and can arise from the bound-state profile alone; the sign-change inference is not isolated.

### E-06: Choice of the integration region

**Claim (verbatim).** "the area is selected so that the total signal due to inter- and intra-band large q-scattering are all well covered." (p. 9)

**Check.** See E-05, point 1: the annulus (0.19-0.52 Å⁻¹ with a = a_Se; 0.27-0.73 Å⁻¹ with a = a_Fe) covers the central q1 ring of Fig. 4f (radius about 0.45-0.5 Å⁻¹) and lies well below the q2 and q3 positions (about 1.6 and 2.2 Å⁻¹ if the bright spots are Bragg peaks). The text of p. 8-9 gives two different lattice constants for the same numbers (the Fe-Fe bond length on p. 8, a_Se on p. 9 and in the Fig. 5 caption), which changes the annulus by a factor √2. The p. 9 sentence "0.24/aSe < q < 0.64/aSe" also lacks the π of p. 8 and of the Fig. 5 caption; read literally it would be 0.06-0.16 Å⁻¹, a range the paper itself calls disorder-dominated ("signals at small q ... are usually due to disorder"), so the π is taken as dropped. The range is described as based on the Fermi-surface sketch, and as "slightly smaller" than ranges used for (Li,Fe)OHFeSe (0.18-0.77 or 0.37-0.74 in units of 1/a_Se), which are also large fractions of the zone. Calculations for three annuli (S15, missing) check the area only.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 4f (arrows q1-q3), Fig. 5e-h, pp. 8-9; the q scale rests on the assumption that the bright spots are Bragg peaks
- **Would settle it:** FFT axes labelled in Å⁻¹ or π/a, the annulus drawn on Fig. 4f, and the q-channels identified in Fig. 5g
- **Summary:** The annulus lies below the q2 and q3 features of Fig. 4f, against the stated aim of covering large-q scattering; the low-q scattering of the Fig. 5j-k pockets is covered but not argued.

### E-07: Robustness to the integration area (S15)

**Check.** The evidence is S15 (missing). Even if shown, three annuli with the same inner centre test one choice, not other artefacts (windowing, origin, symmetrisation, noise).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-06
- **Basis:** paper: p. 9, S15 not available
- **Would settle it:** S15
- **Summary:** The robustness test is in missing material and addresses only the area.

### E-08: Two further defects (S16, S17)

**Check.** The evidence is S16-S17 (missing). The bound-state energies are given as 6.4 and 9.0 meV without signs; the first falls inside the −1.7 to −7.5 meV range of Fig. 3f only if negative, and 9.0 meV is outside the range of the type A histogram (D-04).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9, S16-S17 not available
- **Would settle it:** S16-S17
- **Summary:** The replication on two other defects is in missing material.

### E-09: Application of DBS-QPI to (Li,Fe)OHFeSe

**Check.** Ref. 26 (opened, C-010) applies the phase-referenced analysis to impurities in (Li1−xFex)OHFe1−yZnySe, finds opposite signs at ±E_B, and calls it consistent with a nonmagnetic impurity in s±; the same paper includes a field test on the impurity and a control experiment on a second impurity [C-010]. The paper's citation is accurate; the controls of the cited work are not reproduced here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-010
- **Summary:** Ref. 26 reports a sign-changing conclusion from DBS-QPI in this compound.

### E-10: Nine-ring features

**Check.** Fig. 4f-h show a ring around Γ and eight rings around the Bragg points, four-fold symmetrised (caption). Fig. 4f-h have no q axes (P-17).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4f-h show the nine-ring pattern; the similarity with refs. 13 and 34 was not checked.

## Group E summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate (E-01 lowered to Minor in Phase 7)
- Claims that other groups depend on: E-01, E-04, E-05
- Registry changes made in this phase: none
