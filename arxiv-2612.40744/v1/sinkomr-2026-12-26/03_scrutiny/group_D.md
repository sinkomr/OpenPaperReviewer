# Phase 3: Group D, Mechanism in the model

### D-01: Equal gaps (isophragmic aging)

**Claim (verbatim).** "from avalanche to avalanche we find that forward and reverse gaps become equal, i.e. g˜︁k+ = g˜︁k− to statistical precision." (p. 5; Fig. 4)

**Internal evidence.** Fig. 4: g+ and g- merge near t = 1 and stay together, average of 500 realizations.

**Literature.** The companion [62] shows the same merging for lattice sizes up to 256^2 [C-004].

**Alternatives.** Extremal selection always removes the lower of the two gaps, which by construction drives them together; this explains the equality rather than undermines it.

**Standard practice.** Size dependence is in [62], not here (P-11).

**Strongest reading.** The two ensemble-mean gaps coincide in the model after a transient.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; C-004
- **Summary:** Shown in Fig. 4 and in the companion work.

### D-02: Gap shifts at the step

**Claim (verbatim).** "Immediately after the strain step, we therefore have g˜︁K+ = g˜︁W + ∆ΣK and g˜︁K− = g˜︁W − ∆ΣK" (p. 6)

**Internal evidence.** With g_W = 0.655 and a stress drop 2μΔλ = 0.20 (Fig. 4, and μ = 10, Δλ = 0.01), the equations give g+ = 0.855 and g- = 0.455. The circles in Fig. 4 labelled as values at λ2 are at 0.74 and 0.38 (±0.01): shifts of +0.085 and −0.275. The difference g+ − g- is 0.36, near but below 2×0.20.

**Literature.** Not needed.

**Alternatives.** The plotted curve may be the last avalanche record while the circles are instantaneous minima, which can lie below it; the paper does not say.

**Standard practice.** Definition of the plotted gap (P-6).

**Strongest reading.** g+ exceeds g- immediately after the step by roughly 2ΔΣ; the individual values do not equal g_W ± ΔΣ as plotted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, p. 6
- **Would settle it:** State what the curve and circles each average.
- **Summary:** Plotted jumps do not match the stated equalities.

### D-03: Reverse events dominate after the step

**Check.** Fig. 4 has g- below g+ after the step and the stress rises; [62] analyses the same ordering [C-004]. No direct count of reverse against forward triggers is shown here, but the stress rise follows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from the gap ordering and the rising stress.

### D-04: Peak at cavity clearance

**Claim (verbatim).** "the Kovacs peaks visible in the stress/time graph turn out to be formed at the time of the clearance of the cavity." (p. 6)

**Internal evidence.** Asserted. No figure marks a clearance time or compares it with the peak time across the parameter sets of Figs. 2 and 3. Fig. 5e inset shows the half-width rates approaching the pure-relaxation ones near t ≈ 3.6, which is suggestive only.

**Literature.** The companion [62] compares clearance with the peak in the mean-field model and finds them nearly coincident for its protocols (Fig. 24), but also describes peaks formed before clearance (Fig. 27). The lattice runs of Figs. 2 and 3 here are not tested [C-004].

**Alternatives.** The peak could instead be set by the balance of trigger and avalanche stress changes.

**Standard practice.** A plot of clearance time against peak time.

**Strongest reading.** A cavity opens at the step and closes later, on a time scale comparable to the peak.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-004
- **Would settle it:** Peak time against clearance time for every t_W and Δλ.
- **Summary:** Coincidence not shown for these runs; the companion supports it only in mean field.

### D-05: Low reverse population grows linearly

**Claim (verbatim).** "To first order, the size of this population grows linearly with waiting time as measured by number of plastic events." (p. 7)

**Internal evidence.** No count of that population against waiting time is plotted. The text points to Fig. 5d, whose axis 'P_mode' (0.7 to 1.4, the same range as the peak heights in Fig. 5a) appears to be the height of the mode, not a population of low strengths; its dashed curve rises and bends over, linear only between t ≈ 1 and 2.25. The text then ties this to the linear peak-time law, which C-02 contradicts.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Plot the population in the stated interval against n_W.

**Strongest reading.** The reverse-strength distribution changes steadily during the wait.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a,d, p. 7
- **Would settle it:** Direct count of sites in the interval against n_W.
- **Summary:** The quantity said to grow linearly is not plotted.

### D-06: Step destabilizes reverse sites

**Claim (verbatim).** "In the reverse direction, an interval of low plastic strengths whose width is proportional to the strain step gets destabilized." (p. 8)

**Internal evidence.** The paper uses 'unstable' for strengths below the current gap (record), not only for negative dressed strength: p. 8 calls forward sites 'previously unstable' although the forward gap was positive. In that sense, lowering all reverse dressed strengths by ΔΣ (Eq. (2)) drops those within ΔΣ above g_W below it.

**Literature.** Not needed.

**Alternatives.** Read as mechanical instability the sentence would fail, since the reverse gap stays positive (Fig. 4); the paper's usage excludes that reading.

**Standard practice.** An explicit definition of destabilized would help (wording note).

**Strongest reading.** The step drops an interval of reverse sites below the pre-step gap.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6 equations, p. 8
- **Summary:** Follows from the stated equations in the sense the paper gives to unstable.

### D-07: Which barriers age and which rejuvenate

**Claim (verbatim).** "the application of a strain step causes an aging of energy barriers along the direction of loading while at the same time rejuvenating those opposite to it" (Abstract)

**Internal evidence.** The body says the opposite. Page 6: forward barriers 'undergo some rejuvenation'. Page 8: aging is accelerated 'in the reverse and forward directions' respectively with rejuvenation, 'The lower tail of P(x−) overages while P(x+) rejuvenates' (Fig. 5 caption). Page 9: reverse barriers 'age even more' while forward ones 'can unage'. Forward is the loading direction. Page 9 also has a similar slip ('rejuvenated low-lying reverse barriers').

**Literature.** The companion [62] is consistent with the body [C-004].

**Alternatives.** One reply: 'direction of loading' means the direction of the unloading step, which would match the body. The Fig. 4 caption and p. 8-9 define it as the forward (initial loading) direction, so the reply fails.

**Standard practice.** Consistency of abstract and body (P-6).

**Strongest reading.** The step drives the two directions oppositely: it ages barriers opposite to loading and rejuvenates those along it. Only the assignment of directions in the abstract is wrong.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Abstract against Fig. 5 caption and p. 8-9
- **Would settle it:** Swap the two directions in the abstract.
- **Summary:** Opposite evolution of the two directions holds, but the abstract assigns aging and rejuvenation the wrong way round.

### D-08: Direction dependence causes non-monotonicity

**Claim (verbatim).** "This direction-dependent evolution of forward and reverse barriers turns out to be responsible for the non-monotonic stress relaxation." (Abstract)

**Internal evidence.** The abstract places the sentence within 'The analysis of our model reveals'. In the model, avalanches tend to lower the stress and only reverse trigger events raise it (p. 5, p. 7), so the rise comes from the transient excess of reverse triggers (Figs. 4, 5). No variant without directional barriers is simulated (an optional control).

**Literature.** The companion's mean-field analysis supports the directional mechanism in this model [C-004]. Independent relaxation modes also give a two-step peak [C-001] [C-002], so directionality is not necessary for the effect in general.

**Alternatives.** For the materials, linear response or an independent-mode spectrum is not excluded (P-8); this is judged under C-05 and E-01. Logarithmic linear response [C-001] gives Δt_P/t_W ≈ Δλ/(λ1−1−Δλ) = 0.17 (polymer, 0.005; measured about 1.8) and 0.11 (knit, 0.01; measured about 0.5). With the empirical prefactor 2.6 that [C-001] needed this is 0.43 and 0.29, so the test is not decisive (this review's estimate).

**Standard practice.** A control with scalar barriers, or a material test separating the two, would strengthen the extension to materials.

**Strongest reading.** In this elastoplastic model the peak arises from the direction-dependent evolution of barriers.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract, p. 5-7, Figs. 4-5; C-004
- **Summary:** Holds as a statement about the model; it does not establish the mechanism in the materials.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see the registry
- Registry changes made in this phase: none
