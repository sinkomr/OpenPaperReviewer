# Group D: Mobility

### D-01: Length scaling in gated TLM

**Check.** Fig. 4 shows Rtotal rising in order with L for one W = 50 µm E3 set, with peak values close to linear in L (about 0.43, 1.13, 2.03, 2.78, 3.60 kΩ). 'Most devices' is asserted; fit residuals, rejected fits and Rc are not reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown for one E3 set; fit quality for the rest is not reported.

### D-02: Hole mobility values

**Claim (verbatim).** "For hole mobility, E3 exhibits the highest mean value of 2713 (SD = 245) cm2 V-1 s-1, followed by E1 with 2679 (SD = 353) cm2 V-1 s-1, while E2 shows the lowest value of 2213 (SD = 102)" (§3, p. 7)

**Internal evidence.** Legend and points agree with the text. Treating N as independent, standard errors are about 68 (E1), 23 (E2), 52 (E3), so E3 − E1 = 34 ± 86 is zero within error: 'E3 highest' is not a resolved ordering. What N = 27, 20, 22 counts is not stated. No uncertainty from Cg, length correction or fit is given.

**Literature.** Ref. 25 shows mobility depends strongly on extraction method [C-001].

**Alternatives.** p. 7 states that each strategy's own CV data were used; the values are not shown, so this step cannot be checked.

**Standard practice.** P-20, P-23.

**Strongest reading.** E2's mean hole mobility is about 0.5e3 cm2 V-1 s-1 below E1 and E3 as extracted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5b; §2
- **Would settle it:** Give Cg per recipe, define the unit of N, and state uncertainties of the E1–E3 differences.
- **Summary:** Numbers match the figure; E3 and E1 are indistinguishable and the inputs are not given.

### D-03: Electron and hole trends

**Claim (verbatim).** "A systematic dependence on encapsulation approach is observed for both electron and hole mobility distributions, with both carrier types displaying a similar trend." (§3, p. 7)

**Internal evidence.** Electrons: E1 2683 > E3 2406 > E2 2077. Holes: E3 2713 ≈ E1 2679 > E2 2213. Electron values are not stated anywhere in the text.

**Literature.** None.

**Alternatives.** None needed.

**Standard practice.** P-3.

**Strongest reading.** E2 is lowest and E3 above E2 for both carriers.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a, b
- **Would settle it:** Describe the two orderings separately.
- **Summary:** E2 is lowest for both, but E3 versus E1 differs between carriers.

### D-04: Seeding costs mobility

**Claim (verbatim).** "The improved electrical performance, however, is accompanied by reduced carrier mobility" (Abstract; §4)

**Internal evidence.** E2 is 23% (electrons) and 17% (holes) below E1. E3, also seeded, is 10% below for electrons and 1% above for holes. So the penalty belongs to the unannealed seeded recipe as extracted. The abstract's next sentence and §3 p. 7 already say the anneal recovers it, so this scoping is the paper's own.

**Literature.** Ref. 25 reports 2950 cm2 V-1 s-1 hole mobility for a seeded, unannealed wafer with a different gate stack [C-001]; not directly comparable.

**Alternatives.** (i) Different n0; (ii) chip-to-chip variation. Neither is excluded. Capacitance differences are addressed by the per-strategy CV data (p. 7), though no values are shown.

**Standard practice.** P-23, P-24.

**Strongest reading.** Without the anneal, seeded devices gave lower extracted mobility than direct ALD on the chips measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a, b
- **Would settle it:** Cg per recipe, µ(n) curves, and replicate chips with and without seed.
- **Summary:** Holds for E2 as extracted; chip replication is unstated and the per-recipe Cg values are not shown.

### D-05: Scattering as cause

**Claim (verbatim).** "likely due to increased graphene-dielectric interface scattering" (Abstract; §3; §4)

**Internal evidence.** The evidence is the mobility difference and its partial recovery after the anneal, which is consistent with an interface origin but does not isolate it. §3 p. 7 presents it as a suggestion ('may originate'). Not marked headline: it is a hedged explanation in the abstract and no measured result depends on it.

**Literature.** The abstract of ref. 21 reports the dielectric constant and morphology of seeded Al2O3, not scattering [C-005]; the paper cites it for the mechanism, which the abstract does not address.

**Alternatives.** Damage to graphene from e-beam Al; residual density; chip variation. The devices are back-gated and CV was measured per strategy (p. 7), so capacitance is a less likely cause.

**Standard practice.** A direct probe of disorder (P-10).

**Strongest reading.** Interface scattering is one candidate explanation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3, p. 7; no measurement of scattering or interface
- **Would settle it:** µ(n) and n0 analysis, Raman before and after Al deposition, contact and capacitance comparison.
- **Summary:** A hedged mechanism with no measurement separating interface scattering from damage or chip effects.

### D-06: Annealing restores mobility

**Claim (verbatim).** "An additional annealing step restores the carrier mobility" (Abstract; §4)

**Internal evidence.** Hole: E2 2213 → E3 2713, E1 2679: recovered. Electron: E2 2077 → E3 2406, E1 2683: (2406 − 2077)/(2683 − 2077) = 54% of the loss recovered, leaving a deficit of 277 ± 89 cm2 V-1 s-1 (standard errors from Fig. 5a, N as independent). The body text says 'partially recovers' relative to E2; the abstract says 'restores'.

**Literature.** None.

**Alternatives.** The E3 − E2 gain could be chip variation (one recipe per chip is not excluded).

**Standard practice.** Match abstract to data (P-11).

**Strongest reading.** With the anneal, extracted hole mobility returns to the direct-ALD level and electron mobility recovers in part.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a, b; p. 7 ('partially recovers')
- **Would settle it:** Say 'restores hole and partly restores electron mobility', and replicate E2/E3 chips.
- **Summary:** Holes recover fully; electrons recover only about half, as Fig. 5a shows.

### D-07: Above 2000 for all recipes

**Claim (verbatim).** "Mobilities exceeding 2000 cm2 V-1 s-1 are maintained across all encapsulation strategies." (Abstract; §3)

**Internal evidence.** All six means in Fig. 5 exceed 2000 (lowest 2077, E2 electrons). Individual points reach about 1850 (E1) and 1900 (E2), so the statement holds for means, which is the natural reading beside the reported means. The absolute scale depends on the unreported Cg (A-05).

**Literature.** Values are unexceptional for CVD graphene (ref. 23 abstract reports about 6200 [C-004]).

**Alternatives.** None beyond A-05.

**Standard practice.** Say 'mean'.

**Strongest reading.** Mean extracted mobilities exceed 2000 cm2 V-1 s-1 for all recipes.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** All six means exceed 2000; a few individual values fall below.

### D-08: Transport preserved

**Claim (verbatim).** "demonstrating the preservation of high-quality transport within the encapsulated GFET architecture" (§3, p. 7)

**Internal evidence.** Unencapsulated devices were measured (Fig. 2) but no mobility or hysteresis is given for them. 'Preservation' is a before/after statement with no 'before'.

**Literature.** The abstract of ref. 14 reports mobility maintained after Al2O3 encapsulation on a different platform [C-009]; it does not supply this baseline.

**Alternatives.** Encapsulation could have raised or lowered mobility; the data cannot say. 'Preservation' could also be read as 'maintained across recipes' (same sentence, p. 7), which D-07 covers; neither the abstract nor §4 claims preservation relative to bare devices, so only this phrase needs changing.

**Standard practice.** Baseline control (P-7).

**Strongest reading.** Encapsulated devices have mean mobilities of 2100–2700 cm2 V-1 s-1.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5 (E1–E3 only); p. 4 (60 unencapsulated devices measured)
- **Would settle it:** Report mobility of the unencapsulated devices, extracted the same way, ideally before and after encapsulation.
- **Summary:** No mobility before or without encapsulation is given, so preservation is not shown.

### D-09: Narrower distributions

**Check.** Fig. 2e SDs are 0.08 V against 0.38 V; Fig. 5 SDs are 77–245 against 353–429 cm2 V-1 s-1. As a description of the plotted data this holds; whether it is a property of the recipe is judged in B-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Plotted SDs are smaller for seeded recipes; selection caveat is treated in B-04.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04
- Registry changes made in this phase: none
