# Group C: Longitudinal conductivity

### C-01: Measured longitudinal conductivity

**Claim (verbatim).** "In Fig. 3(a), we plot the real part of the optical conductivity obtained from THz time-domain spectroscopy (THz-TDS) measurements" (Sec. III A, Fig. 3(a), p. 3)

**Internal evidence.** All five curves fall from about 6000 (4500 at 100 K) Ω−1cm−1 at low frequency. Above 1.5 THz they separate widely: at 2.4 THz about 200 at 10 K against about 2000 at 5 K and 1000 at 20 K (±200), with no systematic temperature order.

**Literature.** Ref. 22 measured a 42 nm film of the same compound on sapphire with the same kind of formula [C-002].

**Alternatives.** The 10 K dip can be noise, drift between sample and reference, or the time cut. Temperature alone is unlikely to give a non-monotonic factor of ten between 5, 10 and 20 K.

**Standard practice.** P-2, P-7, P-9: no uncertainty, no repeat, no ns or substrate thickness for the Tinkham analysis (see A-02).

**Strongest reading.** A Drude-like real conductivity of several thousand Ω−1cm−1 below about 1.5 THz, with an absolute scale that depends on unstated inputs and an unquantified high-frequency uncertainty.
- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a); paper: Fig. 5 caption; C-002; C-005
- **Would settle it:** State ns, substrate thickness and d used; show repeat runs or error bands.
- **Summary:** The spectra show a metallic roll-off, but the absolute scale and the high-frequency part are not established.

### C-02: Agreement of model and data in σxx

**Claim (verbatim).** "In Fig. 3(b), we present our simulation results, which show good qualitative agreement with the experiment." (Sec. III A, p. 3)

**Internal evidence.** I reproduce Fig. 3(b) with intraband plus interband Kubo terms, three pairs, µ(T) from Eq. A19 and g = 2: 6146 and 4816 Ω−1cm−1 at 0.25 THz for 5 and 100 K. With g = 1 and µ0 = 43 meV the values halve. Raising µ0 to 48.8 meV with g = 1 restores the 5 K curve to within 4% from 0.25 to 2.5 THz (100 K then 3550).

**Literature.** Each Weyl node here is non-degenerate: the compound is a half-metal [C-003].

**Alternatives.** A single Drude term with a fitted weight and rate would match the same curves.

**Standard practice.** P-11, P-12: µ, γ0 and γ are chosen without a stated procedure.

**Strongest reading.** The claim is only of qualitative agreement (Sec. III A, p. 3), and σxx depends steeply on µ (Fig. 6a, p. 5), so a modest change of µ absorbs the factor of two in σxx. It does not do so for σxy or θF (F-02).
- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3; paper: Eq. 5; C-001
- **Would settle it:** State g, and fit µ0, γ0 and γ by a stated procedure.
- **Summary:** The roll-off and size agree qualitatively; parameters are hand-set and the plotted curves need an unstated g = 2, which a higher µ could absorb for σxx alone.

### C-03: Pair counting

**Claim (verbatim).** "We consider a single pair of Weyl nodes to compute the optical conductivity and multiply the result by a factor of 3." (Sec. III A, p. 3)

**Internal evidence.** Eq. 5 carries a "spin degeneracy factor g" whose value is never given. Three pairs with g = 1 give Re σxy = 500 Ω−1cm−1 at µ = 43 meV; Fig. 4 shows 1000. Figs. 3(b), 4 and 6 are all reproduced with g = 2.

**Literature.** The compound is half-metallic with spin-minority states gapped [C-003], and the paper itself counts three pairs, six nodes, in total.

**Alternatives.** A different k-integration measure could also give a factor of two; my code recovers the analytic e²Q/(2πh) with g = 1, so the equations as written do not.

**Standard practice.** P-6, P-10, P-12.

**Strongest reading.** The calculation describes three pairs counted twice.
- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 5; paper: Figs. 3(b), 4; C-003
- **Would settle it:** State g. If g = 2 was used, justify it or set g = 1 and redo Figs. 3(b), 4, 5(b) and 6.
- **Summary:** The plotted values need a further factor of two (g = 2) that is never stated and has no basis for spin-polarized nodes.

### C-04: Choice of chemical potential

**Claim (verbatim).** "The chemical potential is kept at 43 meV, which is close to the values reported in recent studies.14,22" (Sec. III A, p. 3)

**Internal evidence.** With µ fixed at 43 meV the 100 K model σxx is 6776 Ω−1cm−1 at 0.25 THz, above the 5 K value; Fig. 3(b) shows about 4600. µ(T) from Eq. A19 with µ0 = 43 meV reproduces it.

**Literature.** Ref. 14 places the nodes 60 meV from the neutrality point [C-003]. Ref. 22 uses 50 meV in an illustrative two-band model [C-002].

**Alternatives.** None needed.

**Standard practice.** P-6.

**Strongest reading.** µ0 = 43 meV, with µ lowered at higher temperature, is a reasonable choice of the right order.
- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-003; paper: Fig. 3(b)
- **Would settle it:** Say that µ0 = 43 meV and that µ(T) enters Figs. 3(b) and 5(b).
- **Summary:** 43 meV is of the order of the cited values, but the plotted curves use µ(T), not a fixed value.

### C-05: What drives the temperature dependence

**Claim (verbatim).** "the leading-order temperature effect that qualitatively captures the data is due to the temperature dependence in the scattering rate" (Sec. III A, p. 3)

**Internal evidence.** Re σxx(0.25 THz, g = 2) at 5 and 100 K: 6155 and 6776 Ω−1cm−1 with µ fixed at 43 meV and γ0 + γT; 6146 and 6840 with µ(T) and the scattering rate held at its 5 K value; 6146 and 4816 with both, as plotted.

**Literature.** No outside source needed.

**Alternatives.** A different γ would change the balance; these numbers use the paper's γ = 0.034 meV/K.

**Standard practice.** P-6, P-12.

**Strongest reading.** The temperature-dependent scattering rate is needed for the drop at 100 K, but does not produce it alone: µ(T) is needed too. The paper's conclusions (p. 5) say µ(T) was also accounted for, and Sec. IV (pp. 4–5) names the interplay of doping and scattering, so no conclusion changes.
- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 1, 5; paper: Fig. 3(b)
- **Would settle it:** Say that both µ(T) and γT are needed, and show Fig. 3(b) with each switched off.
- **Summary:** The 100 K drop needs both: at fixed µ, σxx rises with temperature despite more scattering, and with µ(T) at fixed scattering it also rises.

### C-06: Scaling with chemical potential

**Claim (verbatim).** "In the ω → 0 limit the optical conductivity scales ∝ µ2 /(γ0 +γT )." (Sec. III A, p. 3)

**Internal evidence.** At 12 K the dc value is 658, 1691 and 6202 Ω−1cm−1 at µ = 20, 30 and 43 meV: local exponent 3.6 from 30 to 43 meV. The red curve of Fig. 6(a) rises from about 0.5 to 5 between 20 and 40 meV, a factor of ten where µ² gives four.

**Literature.** µ² is the linear-node result.

**Alternatives.** None: the t2 term in the velocity dominates away from the node.

**Standard practice.** P-6.

**Strongest reading.** σ rises steeply with µ and inversely with the scattering rate; µ² holds only for a linear node.
- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 1; paper: Fig. 6(a)
- **Would settle it:** Replace the µ² statement with the model's own dependence.
- **Summary:** The model's σxx rises much faster than µ²: about µ^3.6 between 30 and 43 meV.

## Group C summary

- Verdicts: 0 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
