# Group D: Switching current

### D-01: V carries no supercurrent

**Claim (verbatim).** "Before switching, the superconducting silicide layer provides an effectively zero-resistance path, so current through the residual V overlayer is negligible. Thus, the measured Jsw reasonably reflects the current-carrying capability of the V3Si-containing silicide layer under self-field conditions." (p. 4)

**Internal evidence.** The argument covers normal current in V. It does not cover supercurrent induced in V next to the interface. No V-only or V-removed control exists (P-4).

**Literature.** Zhang et al., for the same V-on-V3Si stack, expect a proximity-induced superconducting layer in V that increases the thickness carrying supercurrent, and take it into account [C-001].

**Alternatives.** Proximitized V adds cross-section, so J in the silicide would be lower than I/(w t). Its size is unknown here; it is small far below the V3Si Tc only if the coherence length in V is small compared with t.

**Strongest reading.** Jsw is the switching current of the bilayer divided by the silicide cross-section.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-001
- **Would settle it:** remove the V (or vary its thickness) and re-measure Ic.
- **Summary:** Proximity supercurrent in the thick V overlayer is not considered.

### D-02: Lower bound on Jsw

**Claim (verbatim).** "we obtain a lower bound of Jsw(7 K) ≈ 4 × 105 A/cm2 for both samples." (p. 4)

**Internal evidence.** At 7 K the switching currents are about 0.09 A (A, Fig. 4a) and, from Jsw, 0.15 A (B). With w = 1 mm (inferred; not stated, only a 2 mm × 1 mm slit) and t = 22 or 37 nm this reproduces 0.39-0.40 MA/cm². The bound holds only if t is truly an upper bound and the current is confined to the silicide. The TEM band of B is about 46 nm (A-04), giving about 3.2e5; proximity current in V (D-01) would lower both. One film per thickness (P-9). The I-V data of B disagree with its R(T) (D-03).

**Alternatives.** Heating at contacts or self-heating lowers Isw, which keeps a lower bound on the critical current of the stack; the two effects above act the other way.

**Strongest reading.** The bilayer strips carry about 0.9 A/cm (A) and 1.5 A/cm (B) of width at 7 K before switching, if w = 1 mm; J of a few 10^5 A/cm² in the silicide if the overlayer contributes little.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fig. 1f, p. 4; C-001
- **Would settle it:** patterned bars of measured width with V removed, thickness from TEM.
- **Summary:** An order of 10^5 A/cm² is plausible, but the lower-bound logic has two open loopholes.

### D-03: I-V characteristics of A and B

**Claim (verbatim).** "Figures 4(a) and 4(b) show the zero-field I–V characteristics of Samples A and B" (p. 4)

**Internal evidence.** A's normal branch gives 10.7 Ω, matching Figs. 2b and 3a. B's gives about 2.85 V at 0.200 A (14 Ω) and 1.1 V at 0.083 A (13.5 Ω), against 7.8 Ω in Figs. 2b and 3b: a factor of 1.7-1.8.

**Alternatives.** Self-heating: unlikely to explain it, since A dissipates about 0.1 W at 0.1 A with no rise in resistance, while B is already at 13.5 Ω at 0.09 W. B's slope also stays nearly constant (13.3 to 14.2 Ω) while the power grows sixfold. A different voltage-probe pair, a different device or geometry, or an axis error would explain it; the paper says nothing (P-7). A probe spacing alone would leave Jsw unchanged; another width or a current-scale error would not.

**Strongest reading.** Abrupt switching in a film labelled B, measured in a configuration or state unlike that of its R(T).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b against Figs. 2b and 3b
- **Would settle it:** state the device and probes used for Fig. 4b, or correct the axis.
- **Summary:** Sample B's I-V normal resistance is about 1.8 times its R(T) value.

### D-04: Comparison with Ref. 18

**Check.** Ref. 18 states 8.7 × 10^5 A/cm² at 5 K for 30 µm bars, with an effective thickness that includes proximitized V [C-001]. A value of 7 × 10^5 at 7 K would have to be read from its Fig. 5b, whose image was not reachable. The two J definitions also differ.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** the temperature and reading used from Ref. 18.
- **Summary:** The 7 × 10^5 figure is not in the source's text.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
