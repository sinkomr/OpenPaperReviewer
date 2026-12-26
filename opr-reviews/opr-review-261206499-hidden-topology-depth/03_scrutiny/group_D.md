# Group D: Effect of interfacial DMI on the type 1 bubble

Re-read before writing: Sec. II E (p. 4), Sec. III C (pp. 7–8), Fig. 5; Wang et al. [52] (C-003) and Büttner et al. [20] (C-006), both read in full text in this run.

### D-01: DMI shifts γ(z) towards π (Néel)

**Check.** Fig. 5(a) shows the whole γ(z) family moving upward with D, with the top layers reaching close to π. With the energy sign convention of Eq. (2) and the profile convention of Eq. (5), positive interfacial D favouring one Néel chirality is the textbook result. The surface layer that is already near the favoured chirality saturates first, as Lemesh and Beach describe: "Increasing the DMI shifts the position of the Bloch layer towards one surface" [C-004].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: the through-thickness variation persists as D increases

**Check.** Every curve in Fig. 5(a) keeps a monotonic γ(z) with a span of at least about π/4, over the D range plotted (up to about 0.55–0.6 mJ/m²). This agrees with [C-004] ("Adding interfacial DMI simply offsets Dsv,i by D in every layer"). The statement is limited to the evolution shown. What happens at larger D is not shown (D-04).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-03: ⟨R⟩ 64.5 → >71 nm, ⟨w⟩ 7.8 → 7.2 nm up to D = 0.6 mJ/m²

**Check.** Fig. 5(b) shows ⟨R⟩ from about 64.6 nm at D = 0 to about 71.5 nm at the last point (D ≈ 0.55–0.6 mJ/m²). Fig. 5(c) shows ⟨w⟩ from about 7.83 to about 7.17 nm. Both trends are monotonic and smooth. The values match the text.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-04: D swept from 0 to 1 mJ/m² in 20 steps

**Claim (verbatim).** "D is varied from 0 to 1 mJ/m2 in 20 equally spaced steps, while Ku = 1.68 × 10^5 J/m3 is held fixed." (Sec. II E, p. 4)

**Internal evidence.** Fig. 5(b,c) plots 12 points, at a spacing of about 0.05 mJ/m², from 0 to about 0.55–0.6 mJ/m². The text quotes results "at D = 0.6 mJ/m2". Nothing is shown or said for 0.6 < D ≤ 1 mJ/m², which by the stated spacing is about eight or nine of the runs. "20 equally spaced steps" from 0 to 1 also implies 21 values (or a step of 1/19), which is ambiguous. One likely explanation, that above about 0.6 mJ/m² the bubble at this field expands, deforms into a strip or leaves the axisymmetric form so the fit fails, is consistent with the growth of R in Fig. 5(b). It is not stated, and if true it is a result worth reporting.

**Literature.** Not applicable.

**Alternatives.** The runs may have been made and simply omitted, or may have failed.

**Standard practice.** P-3, P-12: report all runs, or state which were excluded and why.

**Strongest reading.** Results are reported for D from 0 to about 0.6 mJ/m². Whatever happened above that is not reported.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II E; Fig. 5(b,c)
- **Would settle it:** a statement of what the relaxed state is for D between 0.6 and 1 mJ/m², with an mz map.

### D-05: radius expansion with D agrees with [20, 52]

**Claim (verbatim).** "a systematic expansion of the skyrmion radius … which is in agreement with [20, 52]." (Sec. III C, p. 8)

**Internal evidence.** Fig. 5(b).

**Literature.** Wang et al. [52]: "In general, both R and w increase with D" [C-003]. Büttner et al. [20] give radius against DMI only in figures (their Fig. 2), which were not read quantitatively in this run, and the text read does not state the radius trend in words [C-006]. The radius part of the stated agreement therefore rests on [52], where it holds. Wang et al. treat ultrathin, effectively two-dimensional films, so the agreement is qualitative.

**Alternatives.** Not applicable.

**Standard practice.** Adequate for a qualitative comparison.

**Strongest reading.** As written, qualitatively.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b); C-003

### D-06: wall narrowing with D agrees with [20, 52]

**Claim (verbatim).** "a narrowing of the fitted domain wall, which is in agreement with [20, 52]." (Sec. III C, p. 8)

**Internal evidence.** The narrowing itself is shown (Fig. 5c, D-03). At issue is the stated agreement with the two references.

**Literature.** Both sources were read in full in this run, and both report a different trend. Wang et al.: "In general, both R and w increase with D" [C-003]. Büttner et al.: "Δ is independent of D i for stray field skyrmions and scales linearly with D i for DMI skyrmions" [C-006]. Neither predicts a wall that narrows with increasing D. The paper's narrowing may still be correct for a 50 nm film: there, DMI turns Bloch-like layers towards Néel, and the dipolar cost of Néel walls is known to change the width (C-004, C-005). But that is a different mechanism from the ones in [20] and [52], and it is not in agreement with them.

**Alternatives.** The narrowing could be a genuine thick-film effect, as above, or a fit effect as the helicity changes. Either way, the citation does not support it.

**Standard practice.** A comparison with literature should state the regime of the cited result. The cited works are for effectively 2D walls, where the trend is the opposite or zero.

**Strongest reading.** The simulated ⟨w⟩ narrows with D (D-03). That this agrees with [20, 52] is not the case: both report w increasing with, or independent of, D.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III C; C-003; C-006
- **Would settle it:** a revised sentence that either cites a source for wall narrowing in thick films with depth-dependent helicity, or states that the trend differs from the 2D theory of [20, 52], with the reason.

### D-07: DMI is not required for the type 1 state here

**Check.** The type 1 state at D = 0 (Figs. 1–4) shows this directly, and the statement is carefully restricted to "the particular geometry, field, material parameters, and initialization considered here". Dipolar-stabilised bubbles without DMI are established, e.g. Büttner et al.: "stray fields can stabilize compact skyrmions in the absence of DMI" [C-006]. The metastability caveat of B-03 concerns the type 2 state, not this one.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group D summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03 (abstract sentence 7)
- Registry changes made in this phase: none (D-05 and D-06 were split in Phase 2)
