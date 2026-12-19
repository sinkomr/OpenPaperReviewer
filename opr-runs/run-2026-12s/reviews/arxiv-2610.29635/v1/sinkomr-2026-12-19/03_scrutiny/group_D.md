# Group D: Simulations and limits

### D-01: Vzz along c

**Check.** La sits on a site with a 4-fold axis along c in I4/mmm, which forces η = 0 and Vzz ∥ c; [C-001] reaches the same conclusion ("local C4v symmetry of La, a vanishing η is reasonable") and the paper's Fig. 3 line set is consistent with it (equidistant ladder). This is standard symmetry reasoning. The 4-fold symmetry holds for the paramagnetic crystal; whether the magnetic order keeps Vzz ∥ c is tested by the spacing νQ of the shifted lines. My simulation with B tilted by θ from Vzz at 1.12 T shifts the top line by about 0.005, 0.03 and 0.12 MHz for θ = 2°, 5° and 10° and adds weak extra lines, so the data bound θ to roughly 5–8° (calculation; resolution 0.1 MHz).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Symmetry fixes η = 0 and Vzz ∥ c; the equidistant ladder bounds the tilt of B to a few degrees.

### D-02: Simulated insensitivity of the La 1 lines to small fields

**Check.** I diagonalised the Hamiltonian of Eq. (1) myself (νQ = 3.147 MHz, η = 0, γ = 6.06 MHz/T, B ⊥ Vzz). The 3νQ main line moves by 0.005 MHz at 35 mT, 0.010 at 50 mT and 0.039 MHz at 100 mT (9.441 → 9.402 MHz). The 2νQ line splits by 0.014 MHz at 35 mT, 0.040 at 50 mT, 0.105 at 70 mT and 0.27 MHz at 100 mT (my calculation). With the paper's 0.1 MHz resolution, no change in the 3νQ line below 100 mT and no resolvable 2νQ splitting below 50 mT are what the simulation gives; the statement agrees with Fig. 4(b) and with this calculation. Hussain et al. [C-003] use the same logic (a field would split peaks, so none means a weak field).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** My own diagonalisation reproduces the quoted insensitivity limits.

### D-03: Field at the second La site below 50 mT

**Claim (verbatim).** "Therefore, from the measurements shown here and the data published in Hussain et al. [17] it can be concluded that the magnetic field is smaller than 50 mT" (Sec. IV, p. 4)

**Internal evidence.** The paper's own data cover only the 3νQ line (B-03), which is insensitive below about 100 mT (D-02: shift 0.04 MHz at 100 mT) and starts to move by 0.15 MHz only near 200 mT (my calculation). Using only Fig. 3 the bound is therefore of order 150–200 mT. The 50 mT limit would have to come from the 2νQ line of [17]. But D-02 itself says a 2νQ splitting is "not observable for fields below 50 mT", so an observed absence of splitting excludes fields only above the field at which the splitting would become resolvable. In my simulation the 2νQ splitting equals 0.1 MHz at about 70 mT and 0.15 MHz at 80 mT, so a null result with 0.1 MHz resolution bounds B to about 70 mT; with a coarser resolution or a line broader than the splitting, the bound is larger. The line width of the 2νQ lines in [17] was not extracted. The inference "smaller than 50 mT" thus reverses the logic of the preceding sentence. The agreement with 35 mT of [9] is unaffected: 35 mT lies inside every bound. The conclusions of the paper do not depend on the limit being 50 or 70 mT.

**Literature.** [C-001]: site 1 field 35 mT in the a-b plane, B1,⊥ = 0. [C-003] state that "the internal hyperfine field at 139La is weak (below ∼ 100 G)", i.e. below about 10 mT, a stricter limit than the paper's and lower than the 35 mT of [9]; I did not find its derivation in the text I read.

**Strongest reading.** From the combined data, B at the second site is below about 70 mT (from a 0.1 MHz resolution on the 2νQ line), not necessarily below 50 mT.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, p. 4; D-02; C-003
- **Would settle it:** a νQ or 2νQ spectrum below TN with its linewidth, or the La 1 NQR line near 3.15 MHz (the paper's own suggestion).
- **Summary:** The data bound the field near 70 mT; the stated 50 mT does not follow from the stated simulation.

### D-04: Factor 30 from dipole calculations

**Claim (verbatim).** "The expected magnetic field would be smaller by a factor of approximately 30 taking only dipole field calculations into account [9]." (Sec. IV, p. 4)

**Internal evidence.** The sentence compares the field at La 1 with that at La 2. In [C-001] (Sec. IV) the calculated dipolar couplings for the model of Fig. 2 are A1,∥ = 8.3 mT/µB at site 1 and A2,⊥ = 81.5 mT/µB at site 2, a ratio of 9.8, while the experimental couplings from the NMR spectra are 11.4 mT/µB and 340 mT/µB, a ratio of 29.8. The factor of about 30 is therefore the ratio of the experimental values (35 mT against about 1.04 T), and the dipole calculation gives about 10. [C-001] state that the dipolar model underestimates the site 2 coupling by about a factor 4, "a limitation of the dipole approximation which does not take into account additional contributions of transferred hyperfine coupling". The paper's own Fig. 2 caption describes the black arrows as the "dipolar magnetic field", while the Summary says "transferred magnetic hyperfine fields". The factor stated for the dipole calculation does not match the cited source. No conclusion of the paper depends on the ratio.

**Strongest reading.** The ratio of the two La fields is about 30 from the NMR data of [9]; dipole-only calculations give about 10, and the high-field site's field is mostly transferred.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001 (calculated 81.5 and 8.3 mT/µB; experimental 340 and 11.4 mT/µB)
- **Would settle it:** a statement of which values (calculated or experimental) the factor refers to.
- **Summary:** In [9] the factor 30 is the experimental ratio; the dipole-only ratio is about 10.

### D-05: Lattice anomalies cannot explain the new peaks

**Claim (verbatim).** "Magnetically induced local lattice anomalies (suggested by Hussain et al. [17]) are not sufficient to explain the appearance of additional resonance peaks, which are split exactly by νQ ." (Sec. III, p. 3)

**Internal evidence.** For I = 7/2 and η = 0 the zero-field spectrum has three lines at νQ', 2νQ', 3νQ' (the transitions ±1/2 ↔ ±3/2, ±3/2 ↔ ±5/2, ±5/2 ↔ ±7/2; Eq. (1) at B = 0). A different EFG at a La 2 site (a different νQ') can place at most three lines in the ratio 1 : 2 : 3. The observed lines at 4.2 K, 9.92, 13.09 and 16.22 MHz, have ratios 1 : 1.32 : 1.63, and even the highest line alone, read as 3νQ', would need νQ' = 5.4 MHz (+72%), which would put the other two lines at 5.4 and 10.8 MHz and not at 9.9 and 13.1 MHz. The spacing of the three lines (3.1–3.17 MHz) is what the unchanged νQ gives. Only an additional interaction (the Zeeman field, B-02) accounts for the ladder. The equal spacing to the reading uncertainty (about 2%) bounds an EFG change at La 2 at the 2–3% level; "exactly" is worded more strongly than the data, which carry ±0.07 MHz. Hussain et al. [C-003] considered a hyperfine field and rejected it because "neither La1 nor La2 peaks split" and the frequency dependence was "less pronounced than that of the order parameter"; the new lines address the first argument (the shifted lines are the kνQ + γB ladder, whose central transition is not at νQ), and the second is explained by the offset νQ in 3νQ + γB.

**Alternatives.** An EFG change combined with an additional field would be a mixed scenario; the data bound the EFG change by the spacing.

**Strongest reading.** The additional lines at 13.1 and 16.2 MHz cannot arise from a change of the EFG alone; the data bound any EFG change at La 2 to about 3% of νQ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3, p. 3; C-003
- **Summary:** Lines above 3νQ and equal spacing rule out an EFG-only explanation of the added peaks.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
