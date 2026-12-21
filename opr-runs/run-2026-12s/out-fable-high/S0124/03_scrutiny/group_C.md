# Group C: Magnetic volume and layer asymmetry

Values of MS used below were read from Fig. 7a (± 5 emu cm⁻³): 175 K: 558, 811, 961, 1253; 300 K: 503, 804, 953, 1233, for tCo = 2, 4, 6, 10 nm. Table 1 gives 558, 863, 961, 1253 at 175 K.

### C-01: MS rises from about 550 to about 1250 emu cm⁻³ at 175 K

**Check.** Fig. 7a and Table 1 give 558 and 1253 emu cm⁻³ for the 2 and 10 nm stacks at 175 K, and the 175 K loops in Fig. 6a saturate at matching levels. A note for C-05: the 4 nm stack is 863 in Table 1 but 811 ± 5 in Fig. 7a, a difference of 6% that the paper does not explain; Fig. 6a (830–860, ± 25) does not decide between them. The volume used for normalization and the uncertainty of MS are not stated (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figure, table and loops agree for the two values quoted; the 4 nm value differs between Table 1 and Fig. 7a.

### C-02: MS changes by under 3% for tCo ≥ 4 nm and about 11% for 2 nm

**Check.** From Fig. 7a between 175 and 380 K: 2 nm, 558 → 496, 11%; 4 nm, 811 → 798, 1.6%; 6 nm, 961 → 951, 1.0%; 10 nm, 1253 → 1224, 2.3%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from Fig. 7a: 11%, 1.6%, 1.0% and 2.3%.

### C-03: M0 = 1422 emu/cc at 300 K, consistent with bulk hcp Co

**Claim (verbatim).** "From the fitting, it is calculated that M0 value at 300K is 1422(emu/cc), which is consistent with the reported bulk value for hcp Co (1400–1450 emu/cc) [53, 55, 56]." (Sec. 3.2.1, p. 7)

**Internal evidence.** A least-squares line through MS·tCo against tCo, using the four 300 K values read from Fig. 7a, gives a slope of 1429 ± 97 emu cm⁻³ (standard error from the residuals of a four-point fit). This reproduces the paper's 1422 within reading precision. The paper gives no uncertainty; the fit's own is about 7%. The residuals are not small: the 4 and 6 nm points lie about 210 and 560 units below the line and the 2 and 10 nm points about 440 and 330 above (in emu cm⁻³ nm, against values of 1000 to 12300).

**Literature.** The abstracts of [53] and [56] do not state a bulk value [C-022], [C-010]; [55] was not opened. The 1400–1450 range is the textbook room-temperature value and is not in dispute.

**Alternatives.** None needed for a fit parameter.

**Standard practice.** P-3, P-25: a fitted slope is quoted with its uncertainty. Its absence is a note; the comparison with bulk holds at ± 7%.

**Strongest reading.** The slope of the dead-layer plot equals the bulk Co magnetization within about 7%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a, 7c; Sec. 3.2.1
- **Summary:** An independent refit of the Fig. 7a values gives 1429 ± 97 emu/cc, matching 1422 and the bulk range.

### C-04: δ increases systematically from 0.768 to 0.778 nm

**Claim (verbatim).** "A small but systematic increase in δ of ∼0.768 nm at 175K to 0.778 nm at 380K is observed." (Sec. 3.2.1, p. 7)

**Internal evidence.** Fig. 7b plots four values of δ with no error bars. Refitting Eq. (2) to the Fig. 7a values gives δ = 0.79 ± 0.19 nm at 175 K and 0.80 ± 0.16 nm at 380 K. The standard error of the four-point fit is thus about 0.17 nm, roughly seventeen times the 0.010 nm change the claim rests on. The change comes almost entirely from the 11% fall of MS in the 2 nm stack, one point of four.

**Literature.** None needed.

**Alternatives.** The trend is a property of one sample's MS(T), which the paper elsewhere attributes to very thin Co with a reduced Curie temperature (p. 6), not of an interfacial thickness.

**Standard practice.** P-3, P-19, P-21: a trend is claimed only where it exceeds the uncertainty of the points.

**Strongest reading.** δ is constant within its uncertainty over 175–380 K. That is what the conclusion also says ("temperature-independent"), so no conclusion changes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7a, 7b
- **Would settle it:** error bars on δ from the fit covariance.
- **Summary:** The 0.010 nm change is about seventeen times smaller than the 0.17 nm fit uncertainty of each δ.

### C-05: Each stack contains about 2.6 nm of inactive Co

**Claim (verbatim).** "Each stack thus contains tin ≈ 2 × 0.75 + 1.1 = 2.6 nm of inactive Co, out of 4–20 nm of Co" (Sec. 3.2.1, p. 7)

The rest of the sentence, on the 2 and 10 nm stacks, holds and is judged as C-09 (split in Phase 7).

**Internal evidence.** Three checks from the paper's own numbers.

1. Per stack. With MS normalized to the nominal Co volume, the inactive thickness is 2 tCo (1 − MS/M0). With M0 = 1422 and the 300 K values this is 2.6, 3.5, 4.0 and 2.7 nm for tCo = 2, 4, 6, 10 nm (175 K: 2.4, 3.4, 3.9, 2.4 nm). The 4 and 6 nm stacks lack 0.9 and 1.4 nm more than 2.6 nm. The values printed in Table 1 (863 and 961 at 175 K) give 3.1 and 3.9 nm, so this does not rest on reading the figure.
2. The fit. Eq. (2) as printed removes 2δ from each Co layer, 4δ per stack. A refit of the Fig. 7a values with Eq. (2) gives δ = 0.80 ± 0.17 nm at 300 K, reproducing the paper's 0.777, so the paper's δ comes from Eq. (2) without tox. Its total is 4δ ≈ 3.1 nm per stack, not 2δ + tox = 2.6 nm. With tox = 1.1 nm in the model, as the caption of Fig. 7 says, the same data give δ ≈ 1.05 nm.
3. Thickness. The analysis uses nominal tCo, while XRR puts the 2 and 4 nm stacks 2.1 and 3.1 nm above nominal (A-01). Extra Co would raise the apparent MS, so it cannot explain the larger deficit of the 4 nm stack.

No uncertainty is given for MS. A 5% error on MS of the 6 nm stack moves its inactive thickness by 0.4 nm, not 1.4 nm.

**Literature.** [14], cited for Eq. (2), was confirmed only as a record [C-020]. The abstract of [56] describes dead-layer plots that are non-linear at low thickness [C-010].

**Alternatives.** A dead thickness that depends on tCo; an error in MS of the 4 or 6 nm stack (the 4 nm value differs between Table 1 and Fig. 7a).

**Standard practice.** P-15, P-25.

**Strongest reading.** Between 2.4 and 4.0 nm of Co per stack carries no moment. A common 2.6 nm is contradicted by the two middle stacks and by the paper's own fit, which implies 3.1 nm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7a; Table 1; Eq. (2); Fig. 7 caption
- **Would settle it:** the fit redone with the equation actually intended, with uncertainties on MS and measured thicknesses, showing all four residuals.
- **Summary:** The paper's own MS values give 2.6, 3.5, 4.0 and 2.7 nm of inactive Co; its fitted δ implies 3.1 nm, not 2.6.

### C-06: The top layer is magnetically about 1.1 nm thinner than the bottom layer

**Claim (verbatim).** "making the top layer’s magnetic thickness about 1.1 nm smaller than the bottom layer’s" (Abstract; Sec. 3.2.1, p. 7; Table 1)

**Internal evidence.** The magnetometer measures the summed moment of the two layers. The split into ttop = tCo − 1.85 nm and tbot = tCo − 0.75 nm (Table 1) is not measured; it is constructed from four inputs:

- tox = 1.1 nm, an estimate without uncertainty from one stack, where 1–2 nm is as defensible (B-03);
- the same oxide on every stack (B-05);
- equal dead layers at the two Co/Ir interfaces, although one is Ir grown on Co and the other Co grown on Ir;
- no inactive Co at the Si/Co interface, taken as sharp (B-06) against the paper's own expectation of intermixing there.

The difference ttop − tbot equals tox minus whatever the substrate interface removes. With a Si/Co dead layer of 1.1 nm the layers are equal; with more, the bottom layer is thinner. The total is not pinned either: it is 2.6 nm by the text, 3.1 nm by the fit, and 2.4–4.0 nm stack by stack (C-05), and the nominal thicknesses of the thin stacks are uncertain by more than 1 nm (A-01).

**Literature.** Mixing and alloying at Co/Si interfaces are reported in the paper's own reference [15] [C-007].

**Alternatives.** A substrate-side dead layer as large as the oxide; unequal Co/Ir dead layers. Neither is tested.

**Standard practice.** P-6, P-7, P-11: a layer-resolved statement needs a layer-resolved measurement (polarized neutron reflectometry, element- and depth-resolved dichroism) or reference samples (single Co layers on Si and on Ir, capped and uncapped).

**Strongest reading.** The top layer of the 10 nm stack has lost roughly 1–2 nm of metal to a surface oxide, which the bottom layer has not. Whether the top layer is magnetically thinner than the bottom layer, and by how much, is not determined. Because the narrower statement about the oxide stands, the headline rule gives Major.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03, B-05, B-06, C-05
- **Basis:** paper: Sec. 3.2.1; Table 1 caption; Sec. 3.1.3, p. 4; Sec. 1, p. 1; C-007
- **Would settle it:** polarized neutron reflectometry on one stack, or moments of single Co layers grown on HF-etched Si and on Ir with and without a cap.
- **Summary:** The 1.1 nm difference is the XPS oxide estimate restated; the bottom layer's loss at the Si interface is assumed to be zero.

### C-07: In the 2 nm stack the top layer is almost fully oxidized

**Claim (verbatim).** "For tCo = 2 nm, less than one monolayer of magnetic Co (about 0.15 nm) remains in the top layer, so this layer is almost fully oxidized and the bottom layer carries most of the moment." (Sec. 3.2.1, p. 7)

**Internal evidence.** The 0.15 nm is 2 − 0.75 − 1.1 nm (Table 1 rounds it to 0.2). It is a difference of three numbers each uncertain by several tenths of a nanometre: tox could be 1–2 nm (B-03), δ has a fit error of 0.17 nm (C-04), and the 2 nm stack is 2.1 nm thicker than nominal in total by XRR (A-01), which could add up to 1 nm to each Co layer. The remainder could be anything from zero to more than 1 nm. No measurement of the 2 nm stack's surface (XPS, TEM) is reported.

**Literature.** None needed.

**Alternatives.** A top layer with about 1 nm of metallic Co left, comparable to the bottom layer's 1.25 nm. The 2 nm stack's slow approach to saturation and 11% fall of MS with temperature (p. 6) fit thin or discontinuous Co but do not say in which layer it sits.

**Standard practice.** P-4: uncertainties carried through a subtraction.

**Strongest reading.** The 2 nm stack holds about 1.4 nm of magnetic Co in total (from its MS). How that is divided between the layers is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-03, B-05, C-06
- **Basis:** paper: Sec. 3.2.1; Table 1; Fig. 3b inset table
- **Would settle it:** Co 2p XPS on the 2 nm stack, which would show whether any metallic Co lies under the oxide.
- **Summary:** The 0.15 nm remainder is a difference of numbers uncertain by several tenths of a nanometre each; the 2 nm stack's surface was not measured.

### C-08: Reduced magnetic volume, not reduced moment per atom

**Claim (verbatim).** "The strong thickness dependence of MS is consistent with a reduced magnetically active Co volume rather than a reduced moment per Co atom [53]." (Sec. 3.2.1, p. 6)

**Internal evidence.** MS·tCo is close to linear in tCo with a slope equal to the bulk magnetization within 7% (C-03). A uniformly reduced moment would lower the slope; a fixed inactive thickness gives a negative intercept with a bulk slope, which is what Fig. 7c shows. The middle points fall below the line (C-05), which affects the size of the inactive thickness, not this distinction.

**Literature.** The abstract of [53] concerns structure, coercivity and resistivity of Co films with thickness and does not address the point [C-022]; the claim rests on the paper's own plot.

**Alternatives.** A moment reduced only near interfaces is the same thing as an inactive layer at this level of description.

**Standard practice.** P-25. Met.

**Strongest reading.** As written: the data are consistent with lost volume at bulk moment.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a, 7c
- **Summary:** The dead-layer plot has a bulk-like slope and a negative intercept, the signature of lost volume.

### C-09: The 2 and 10 nm stacks both lack about 2.6 nm of magnetic Co

**Check.** Split from C-05 in Phase 7. The inactive thickness of a stack is 2 tCo (1 − MS/M0). With M0 = 1422 emu cm⁻³ and the 300 K values read from Fig. 7a (503 and 1233, ± 5), it is 2.6 nm for the 2 nm stack and 2.7 nm for the 10 nm stack; with the 175 K values printed in Table 1 (558 and 1253), 2.4 and 2.4 nm. Both are "about 2.6 nm". The statement is true of the two stacks it names; it does not extend to the 4 and 6 nm stacks (C-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7a; Table 1; Sec. 3.2.1
- **Summary:** Recomputed from the paper's MS values and M0: 2.6 and 2.7 nm at 300 K, 2.4 and 2.4 nm at 175 K.

## Group C summary

- Verdicts: 5 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05 (F-02), C-06 (D-09, E-03, E-04, F-01), C-07 (D-10, E-03), C-09 (B-05)
- Registry changes made in this phase: none. In Phase 7, C-05 was split: its first half stays C-05 (Contradicted), its second half is C-09 (Supported).
