# Group F: Context, interpretation and significance

Re-read for this group: abstract, Sec. I (pp. 1-2), Sec. III.E last paragraphs (p. 9), Sec. IV (pp. 9-10); reference [24] (full text, see `04_references/ref_24.md`).

### F-01: "ongoing debate" conventional vs unconventional

**Claim (verbatim).** "The nature of superconductivity in nonsymmorphic In2Bi remains an open question, with ongoing debate over whether it exhibits conventional (BCS-like) or unconventional superconductivity." (abstract)

**Internal evidence.** The abstract cites nothing; the body cites two prior In2Bi studies, [24] and [29].

**Literature.** [24] [C-001] (read) proposes multiband superconductivity and topological surface states with anomalous surface screening; it describes bulk In2Bi as "similar to very pure Nb" and does not claim unconventional bulk pairing. [29] [C-002] (title only) calls In2Bi a "conventional superconductor". So the prior work differs on single-band vs multiband and on the role of surface states, not on conventional vs unconventional bulk pairing as the abstract frames it.

**Alternatives.** Other works not cited might argue unconventional pairing; none is named.

**Standard practice.** P-9.

**Strongest reading.** Prior reports differ over multiband behaviour and topological surface states in In2Bi; no cited work argues for unconventional bulk pairing.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Would settle it:** citation of the works on each side of the stated debate.

### F-02: P63/mmc, centrosymmetric and nonsymmorphic

**Check.** [24] [C-001]: "the non-symmorphic crystal symmetry (implied by the space group P63/mmc)". P63/mmc contains an inversion centre, 6₃ screw axes and c-glide planes, so "nonsymmorphic centrosymmetric" is correct. The paper's own XRD is consistent with the hexagonal cell (A-02).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001

### F-03: what Kuang et al. [24] showed

**Check.** [24] [C-001] reports surface states from nontrivial band topology protected by the screw symmetry, a magnetization signature of surface superconductivity coexisting with bulk superconductivity, and multiband superconductivity ("Such behaviour is in fact expected for multi-band superconductivity arising simultaneously from 2D- and 3D- type Fermi surfaces"). The paper attributes the multiband conclusion to the "first pricipal calculation"; in [24] it rests on experiment (Hc2(T), κ2/κ) interpreted with DFT and tight binding. A minor misdescription that does not change what is cited.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001

### F-04: single gap "rather than" multiband, against [24]

**Claim (verbatim).** "Superfluid density ρs(T) and electronic specific heat ∆C(T) consistily shows a fully-gapped superconductivity rather than a multiband superconductivity." / "arguing against line or point nodes and multiband superconductivity as described by W.Kuang and et.al [24]." (Sec. I p. 2; Sec. IV pp. 9-10)

**Internal evidence.** Full-gap and multiband are not alternatives: a multiband superconductor can be fully gapped on every sheet. The paper's argument against multiband rests on single-gap fits of ρs (C-05) and Cel (D-10) above ≈ 0.26-0.33 Tc, and on the exponential-vs-power-law comparison (C-03), which addresses nodes, not band count. No two-gap model (e.g., the two-gap α-model or γ-model) is fitted and compared. The Table I spread (3.47-4.05) and the Cel fit's unexplained low-T limit (D-10) are compatible with, though not evidence for, a second gap. The paper also mentions an Hc2(T) "upward curvature" (B-03), which [24] treats as a multiband signature, without reconciling it. The temperature dependence of κ2/κ, [24]'s main multiband evidence, is not measured or discussed.

**Literature.** [24] [C-001] (full text): multiband inference from the Maki parameter ratio κ2/κ changing "by a factor of 2" and from Hc2(T); [24] also states that Hc2 data "alone are insufficient to derive information about electron-phonon couplings in different bands", i.e., the two gaps need not differ much. [C-003] notes that the temperature range below ≈ Tc/3 is where gap structure shows.

**Alternatives.** Two weakly coupled nodeless gaps of similar size; a small second gap visible only below ≈ 0.2 Tc. Neither is excluded.

**Standard practice.** P-7, P-32: compare single- and two-gap fits with a stated criterion; measure to ≈ 0.1 Tc.

**Strongest reading.** The paper's data above ≈ 0.26 Tc can be described with a single gap; they do not test, and so do not argue against, the multiband picture of [24].

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5(b), 7, Table I, Sec. IV pp. 9-10; C-001; C-003
- **Would settle it:** two-gap fits of ρs and Cel compared with single-gap fits by a stated criterion, with data to ≈ 0.1 Tc, and κ2(T)/κ from the M(H) curves already measured (Fig. 4(a)).

### F-05: 4.05 "in good agreement" with other families

**Claim (verbatim).** "The strong coupling s-wave superconductivity in In2Bi with 2∆0/kBTc = 4.05 is in good agreement with some Pd/Pb-Bi base alloys [34, 35], A15 compounds [1, 3], Chevrel phases [36], and pyrochlore osmates [37]." (Sec. III.E, p. 9)

**Internal evidence.** No gap values from these references are quoted, so "good agreement" cannot be checked from the paper. The references are described loosely: [34] is β-PdBi2 and [35] is TlBi2 (titles per the records), not "Pd/Pb-Bi base alloys"; [37] (KOs2O6) is titled "Extremely strong-coupling superconductivity", which suggests a much larger ratio than 4.05. None of these references was opened in this run (background, low priority), so the comparison was not checked against them.

**Literature.** Records only (Phase 1).

**Alternatives.** Not applicable.

**Standard practice.** A comparison needs the compared values.

**Strongest reading.** A gap ratio of 4.05 places In2Bi among moderately strong-coupled superconductors; the comparison as stated is too vague to test. It would become testable with the cited gap ratios listed.

- **Verdict:** Unsupported
- **Severity:** Cosmetic
- **Confidence:** Low
- **Blocked by:** D-10
- **Basis:** paper: Sec. III.E p. 9
- **Would settle it:** a table of the cited materials' 2Δ0/kBTc values.

### F-06: significance and scope

**Check.** The paper says the coexistence of reported surface states with "a fully gapped bulk superconducting condensate makes this material particularly interesting" and that "direct experimental identification of a topological superconducting surface state is beyond the scope". This is a hedged significance statement; the scope limitation is stated correctly. It inherits E-03's qualification ("fully gapped" is consistent with but not established by the data), but the statement as an opinion about interest stands.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group F summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
