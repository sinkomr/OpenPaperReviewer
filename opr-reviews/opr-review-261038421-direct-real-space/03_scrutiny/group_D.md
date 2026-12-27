# Group D: Pairing-symmetry interpretation

Passages re-read: pp. 7–11; Fig. 4; SM pp. 17–21, 24; figs. S12–S16. Reading-list files used: ref_44, ref_48, ref_18, ref_51, ref_14.

### D-01: Pairing function odd under σd

**Claim (verbatim).** "This strongly indicates that under the diagonal mirror reflections … the pairing function is odd, and the Josephson critical current changes sign" (p. 8)

**Internal evidence.** The inference runs: gJ ∝ Ic² (B-02); gJ ≈ 0 along md lines (C-06), robust to setpoint and tip (C-05, C-07); for an s-wave tip and a σd-symmetric junction, Ic must vanish on md if the pairing is σd-odd (B-05); for σd-even pairing, Ic may vanish on md only by accident. The step from "zero on the line" to "odd under σd" is therefore an inference to the explanation that makes the zeros necessary rather than accidental. Zeros lying along an entire mirror line, in several maps and with two tips, are hard to get by accident from a σd-even function, whose zero sets generically cross a mirror line rather than run along it. The paper's own model of an extended s± state (fig. S15) does produce zeros or near-zeros (minimum Ic² ≈ 0.035 of maximum in fig. S15F) at some positions, but not along md lines. The measurement is sign-blind (B-06), so the sign change itself is inferred, not observed.

**Literature.** Choubey and Hirschfeld [C-001] derive that, for a d-wave sample and an s-wave tip, Ic vanishes where the sign-changing symmetry is exact. Li et al. [C-010] (abstract, concurrent and independent, Nb tip, FeSe/STO) report the same nodal lines and the same reading.

**Alternatives.** (1) Setpoint, junction-conductance or tip artefact: tested and excluded (C-05, C-07, C-08). (2) A σd-even state with accidental near-zeros on md: disfavoured by the robustness across conditions and by the model in fig. S15, not excluded in general (D-06). (3) An asymmetric junction would remove forced zeros, not create them, so it does not compete. (4) Random Te/Se substitution breaks σd locally; the zero lines persisting through an alloyed surface is not discussed (Q-4), though FeSe/STO (no alloying) shows the same.

**Standard practice.** A tier-3 claim (P-12) needs ordinary explanations excluded by measurement; the instrumental ones are. Independent lines (P-13): the full gap comes from single-particle STS, the sign structure only from SJTM; the paper does not test the sign change by another route (e.g. impurity or QPI phase-referenced methods), and does not reconcile the plain s-wave result of ref. 14 [C-008] (P-48).

**Strongest reading.** The zero lines are what a σd-odd pairing function requires, they are not expected for σd-even pairing, and instrumental origins are excluded; the claim, worded as "strongly indicates", is supported.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B; figs. S6, S7, S15; Eq. (1); C-001; C-010

### D-02: Pairing even under σv

**Claim (verbatim).** "The gJ is maximized at the midpoints between nearest-neighbor Fe atoms, which are in the vertical mirror plane (mv in Fig. 1A), suggesting the superconducting order parameter is even under the vertical mirror reflection" (SM p. 19)

**Internal evidence.** If the pairing were σv-odd, Ic would be forced to zero on mv lines (B-05). The bond midpoints lie on mv (geometry checked against Fig. 1A: σv through the Te/Se projection maps x → −x about that point, leaving the bond midpoint below it fixed) and carry the largest gJ (Fig. 1G, Fig. 3B). A non-zero signal on mv rules out σv-odd pairing; the logic is sound, given a symmetric junction.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1A, 1G, 3B; SM p. 19

### D-03: Consistent with nodeless d-wave proposed by theory

**Claim (verbatim).** "Together with the full superconducting gap revealed by single-particle tunneling spectra (fig. S2), these symmetry properties are fully consistent with the nodeless d-wave pairing symmetry (Fig. 4B) theoretically proposed for both 1-UC Fe(Te,Se)/STO films and heavily electron-doped bulk FeSCs (18, 19, 45, 46)." (p. 8)

**Internal evidence.** σd-odd, σv-even and fully gapped (A-04, A-05) together match B2g (D-04).

**Literature.** Agterberg et al. [C-004] propose a fully gapped nodeless d-wave state for monolayer FeSe, nodeless because SOC is below the gap; Eugenio and Vafek [C-003] list it among the fully gapped candidates. The theory papers treat FeSe, not Fe(Te,Se) (ref_18: Supports in part). Refs. 19, 45, 46 (records checked, not opened) concern FeSe/STO QMC and KxFe2−ySe2.

**Alternatives.** None for a consistency statement.

**Strongest reading.** As written, with the theory proposals made for FeSe-based systems.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: figs. S2, S4; C-003; C-004

### D-04: Nodeless d-wave is the B2g sector, σd-odd, σv-even

**Check.** SM p. 19 gives the A1g and B2g pairing matrices (diag(Δ1, Δ3, Δ1, Δ3) and diag(Δ1, Δ3, −Δ1, −Δ3) in the X/Y basis) and the representation matrices of σv and σd; σd swaps the X and Y blocks, so B2g is σd-odd, and σv is block-diagonal, so both are σv-even. This agrees with Eugenio and Vafek [C-003], who classify s (A1g), d (B2g) and helical p as the fully gapped candidates, and with the paper's citation of refs. 47, 48. The source carries an in-place correction record (2019) whose content was not checked (ref_48).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-05: Plain s-wave highly unlikely

**Claim (verbatim).** "our SJTM results indicate that the plain s-wave (Fig. 4C) … pairing states are highly unlikely since their pairing functions (A1g type) are even under symmetry operations" (p. 8)

**Internal evidence.** For plain s-wave the two pockets carry the same sign, so in the paper's own expression Ic(r) ∝ Σ Δα γα |Wkα(r)|² every term has the same sign and Ic can vanish only where the pocket wavefunctions themselves vanish. Fig. S14D–E show each pocket's contribution non-zero everywhere, and fig. S4A shows comparable single-particle tunneling at the atomic sites where gJ vanishes, so the wavefunctions do not vanish there. The paper states the symmetry reason; the additional same-sign argument is implicit in SM p. 21 and fig. S14.

**Literature.** Fan et al. [C-008] (abstract) concluded plain s-wave for FeSe/STO from impurity experiments; the paper cites this work (ref. 14) but does not discuss the conflict (P-48). This does not change the logic here, but a reader would want the two reconciled.

**Alternatives.** Higher-order tunneling processes could change signs; not considered, and unlikely to produce clean zeros.

**Strongest reading.** Within lowest-order tunneling, a same-sign state cannot produce zeros at sites where single-particle tunneling is finite; as written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: figs. S4A, S14D–E; SM pp. 18, 21; C-008

### D-06: Extended s± highly unlikely to produce the zero lines

**Claim (verbatim).** "These results further support that the s± pairing state is highly unlikely to produce the zero Josephson tunneling lines shown in Fig. 3B." (SM p. 21)

**Internal evidence.** Two arguments. (1) Symmetry: s± is A1g, so zeros on md are not required (SM p. 18), and the paper adds that a uniform component a0,0 is "most likely" present because "there is no symmetry enforcing the cancelation". That is a plausibility argument: A1g permits a0,0 = 0 and zeros, it just does not force them. (2) Model: fig. S15 computes four ratios Δin/Δout (−0.5, −1, −1.6, −2.2) for one model: a five-orbital tight-binding fit for FeSe/STO (ref. 55, not Fe(Te,Se)), hydrogen-like Fe 3d Wannier functions with Zeff = 3.7 at 0.5 nm, no chalcogen p orbitals, no interband pairing or SOC. The topmost layer is Te/Se and its p orbitals usually dominate STM tunneling, so the spatial form of each channel may differ from the model's. Within the model, zeros appear at some positions (fig. S15C, G) and deep minima elsewhere (S15F minimum ≈ 0.035), but not along md with half-cell period. Neither argument tests other Wannier models, tip heights or continuous parameter ranges.

**Literature.** Extended s± for the monolayer was proposed via orbital-antiphase pairing (ref. 54) and hidden s± (ref. 17) (records checked, not opened). Li et al. [C-010] (abstract) reach the same d-wave conclusion from microscopic calculations, which strengthens the case but was not read in full.

**Alternatives.** An s± state with a matrix-element structure that suppresses gJ along md: not excluded beyond the single model. The robustness across tips and setpoints (C-07) argues against fine-tuned accidental zeros.

**Standard practice.** Excluding the main competing state in a tier-3 claim (P-12) needs either a symmetry-forced difference that the data resolve, or a model study shown to be robust to its assumptions (P-2: model code not available).

**Strongest reading.** s± does not require zero lines and, in the one model calculated, does not produce them along md; a general exclusion is not shown, so s± is disfavoured, not excluded.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM pp. 18, 20–21; fig. S15; C-010
- **Would settle it:** s± calculations that include chalcogen p orbitals and span tip height and gap ratios, or a measurement that distinguishes a linear zero crossing of Ic across md (Ic² ∝ distance²) from a non-zero minimum, with a stated noise floor.

### D-07: Model Ic² in very good agreement with the gJ map

**Claim (verbatim).** "Along the diagonal mirror lines of the lattice connecting the next-nearest-neighbor Fe atoms, the Ic2 is zero, which is in very good agreement with our experimentally measured gJ(r) map shown in Fig. 3B" (p. 9)

**Internal evidence.** Fig. 4F and fig. S14B show maxima at the bond midpoints and zeros on md, matching the positions in Fig. 3B (and fig. S13C/S14C, which reproduce Fig. 3B). The zeros on md are built in by the B2g input, so their agreement tests the assignment of the lines to md, not the model's details; the positions of the maxima are a genuine check. No quantitative measure (correlation, residual, peak shape) is given, so "very good" is a visual judgement (P-21).

**Literature.** Model built on C-001.

**Alternatives.** Any σd-odd state would give the same zeros (D-04 identifies B2g as the only nodeless singlet one).

**Strongest reading.** Qualitative agreement of maxima and zero positions; as written, given that the comparison is visual.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4E–F; figs. S13, S14; C-001

### D-08: No pocket mixing at 5 meV, so interband SOC below the gap

**Claim (verbatim).** "Experimentally, no mixing of the two Fermi pockets was observed in 1-UC FeSe/STO film with a 5 meV instrument resolution (51), suggesting the interband SOC in this class of superconducting films is smaller than the gap energy (around 10 meV)." (p. 8)

**Internal evidence.** None in the paper beyond the citation; the full gap is measured directly (A-04, A-05), so nodelessness does not depend on this argument.

**Literature.** Zhang et al. [C-006] resolve two overlapping electron ellipses with 5 meV resolution and report no hybridization gap, but state that finite hybridization is "expected" in 1ML FeSe/STO because of SOC and substrate-broken glide symmetry, and associate the gap minima at the pocket crossings with sign change plus hybridization or with orbital-dependent pairing. The work is on FeSe, not Fe(Te,Se), where Te raises spin–orbit coupling. Agterberg et al. [C-004] state the SOC condition.

**Alternatives.** SOC comparable to but below the gap would still leave the state nodeless; the conclusion is not fragile for FeSe, less established for Fe(Te,Se).

**Strongest reading.** For FeSe/STO, no hybridization gap is resolved at 5 meV, consistent with interband SOC below ~10 meV; the extension to "this class" including Fe(Te,Se) is not shown, and the cited source is more cautious than "no mixing".

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-004
- **Would settle it:** ARPES of the pocket crossing in 1-UC Fe(Te,Se)/STO with resolution below 5 meV.

### D-09: Results consistent with sign-reversal nodeless d-wave

**Claim (verbatim).** "Combined with single-particle tunneling spectra showing the full superconducting gap, our experimental results are consistent with the sign-reversal nodeless d-wave pairing symmetry." (Abstract)

**Internal evidence.** Full gap (A-04, A-05); zero lines on md and maxima on mv (C-06, D-01, D-02); B2g matches both (D-04); model reproduces positions (D-07). All are shown.

**Literature.** C-001, C-003, C-004 support the theoretical side; C-010 (independent, abstract) reaches the same conclusion for FeSe/STO. C-008 reports plain s-wave in FeSe/STO, which the paper does not address (P-48); that is a gap in discussion, not an inconsistency of these data with d-wave.

**Alternatives.** As in D-01 and D-06; for a statement of consistency they do not reduce the verdict.

**Standard practice.** The claim is worded at the strength the evidence allows.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2–4; figs. S2, S4, S6, S7, S13, S14; C-001; C-003; C-010

### D-10: Most compatible with nodeless d-wave

**Claim (verbatim).** "Combined with single-particle tunneling spectra showing the fully opened superconducting gap, our experimental results are most compatible with a nodeless d-wave pairing symmetry for the monolayer Fe(Te,Se)/STO." (Conclusion, p. 11)

**Internal evidence.** Among the candidates considered (plain s, s±, nodal d, helical p, nodeless d), nodeless d-wave is the only one that requires both the full gap and the md zero lines: plain s is excluded (D-05), nodal states by the full gap, helical p by the singlet-tip argument (SM p. 19), and s± is disfavoured though not excluded (D-06). "Most compatible" is a comparative statement that survives D-06's limitation.

**Literature.** As D-09; the unaddressed plain-s-wave result of C-008 is the main conflicting evidence in the literature.

**Alternatives.** s± with an unmodelled matrix-element structure (D-06).

**Standard practice.** Comparative wording matched to the evidence (P-14).

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SM pp. 18–21; figs. S4, S15; C-003; C-008

### D-11: Title: direct real-space imaging of the sign-reversal state

**Claim (verbatim).** "Direct real-space imaging of sign-reversal superconducting state by scanning Josephson tunneling" (Title)

**Internal evidence.** What is imaged is gJ ∝ |Ic|² (B-02), which the paper itself says cannot determine the sign of Ic (B-06, SM p. 21) and describes as "partial phase-sensitivity". The sign reversal is inferred from the positions of zeros via a symmetry argument (D-01) and from the exclusion of alternatives (D-05, D-06), the second of which is model-dependent. The images are direct and real-space; the sign reversal is not imaged directly but deduced. The SM's comparison with the SQUID experiment (ref. 3) notes the key difference itself: here the interference is always destructive and cannot be tuned to constructive, so the sign is not read out.

**Literature.** C-001 (|Ic| only accessible); C-007 (a reference channel is needed to detect a sign change in an STM junction).

**Alternatives.** The image is equally the image of a non-sign-reversing state with zeros on md, if such a state exists for reasons not modelled (D-06).

**Standard practice.** Title matched to results (P-14): the title states as direct what the text calls consistent with.

**Strongest reading.** Direct real-space imaging of Josephson-tunneling zero lines whose positions are those a sign-reversing (σd-odd) state requires; the sign reversal is inferred.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM pp. 21–22; Fig. 3; C-001; C-007
- **Would settle it:** a measurement that reads the relative sign, for example interference against a reference channel of known phase (as in ref. 32) or tuning the interference from destructive to constructive.

### D-12: Precise evidence for destructive interference of antiphase condensates

**Claim (verbatim).** "Our findings provide precise microscopic evidence for the destructive quantum interference from antiphase superconducting condensates directly in real space within the lattice unit cell" (Conclusion, p. 11)

**Internal evidence.** Destructive interference between pocket channels is the model's explanation of the zeros (fig. S14D–E show non-zero Ic+ and Ic− that cancel on md). The data show zeros; that they arise from cancellation of two non-zero antiphase channels, rather than from suppressed channels, is supported by the finite single-particle tunneling at those sites (fig. S4A) and by D-05, but the antiphase character rests on the same inference as D-11. "Precise" is not backed by a quantitative measure of the zeros (C-06: no on-line profile, no uncertainty).

**Literature.** C-001; C-010 (same interpretation, independent).

**Alternatives.** As in D-06.

**Standard practice.** As D-11 (P-14, P-21).

**Strongest reading.** Real-space evidence, consistent with destructive interference between antiphase pocket condensates and best explained by it, within the unit cell; neither "precise" nor a direct demonstration of the antiphase relation.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: figs. S4A, S14D–E; Fig. 3B; C-001
- **Would settle it:** as for D-11, plus a quantitative on-line/off-line gJ profile with a stated noise floor.

### D-13: Suppression near a defect is consistent with sign reversal

**Claim (verbatim).** "As shown in Fig. S16, the Josephson tunneling signal gJ(r) is suppressed around a defect marked by the red dashed circle, which is consistent with the sign-reversal superconductivity." (SM p. 24)

**Internal evidence.** Fig. S16 shows a bright topographic protrusion with reduced gJ over about 1 nm. The defect is not identified (adatom, vacancy, substitution; magnetic or not). Suppression near a magnetic defect, or a local change in tunneling geometry over a protrusion, is expected for any pairing state, so the observation is consistent with sign reversal and equally with its absence.

**Literature.** C-008 (abstract) reports that magnetic adatoms suppress superconductivity in FeSe/STO and non-magnetic ones do not; a non-magnetic defect suppressing gJ would therefore be the informative case, which is not established here.

**Strongest reading.** As written; the observation is consistent with but does not discriminate sign reversal (Q-9).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: fig. S16; C-008

## Group D summary

- Verdicts: 9 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-06, D-09 (E-02, F-02, F-03)
- Registry changes made in this phase: none
