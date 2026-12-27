# Group E: Critical-current oscillations and interference

Sources opened for this group: C-001 (Ref. [16], full text), C-002 and C-003 (abstracts of Refs [23c], [23e]). The figure on which this group rests, the Ic(H) diagram cited as "Ref. [XX]" and "figure 26" (with its inset and the Cu20wt%Nb H x T diagram), is not in the PDF, which has no figure after Fig. 18. Recomputations are mine.

### E-01: Central maximum, long tail and oscillations of period 24 Oe

**Claim (verbatim).** "The critical current I c(H,T) shows a central maximum at low fields, followed by a long tail and small oscillations of period ΔH≈24 Oe" (Abstract, p. 1)

**Internal evidence.** The evidence is the Ic(H) diagram "normalized for Ic(0) = 156 mA" with a fitted line (pp. 30-32): absent from the PDF. What can be seen are the I(V) families it was drawn from. Fig. 18 (4 K, Cu20wt%Nb) shows the onset current falling from about 0.16 A at 0 Oe to about 0.095 A at 16 Oe, a maximum at zero field. The same figure appends a sub-panel labelled "VH22 Oe to VH42 Oe" whose x-axis starts at 0.20 and whose onsets run to about 0.28 on that axis; read on the same scale as the 0 to 16 Oe panel this would put Ic at about 22 Oe above Ic(0), which a central maximum excludes, but the axis labels (mA in one panel, A in the other) do not allow a reading. Fig. 17 (4 K, same sample) shows onsets near 35 to 40 mA with no field dependence between 1.9 and 20 Oe, a conflict with Fig. 18 (D-04). Fig. 16 (2 K) has about 40 curves, labelled "VH5 to VH200", from which an Ic(H) with 5 Oe spacing could be built (about five points per 24 Oe period); the plot cannot be read to that precision. No Ic values are tabulated; no uncertainties; no second sample.

**Literature.** C-003 (abstract of [23e]): critical currents of a 3D assembly of Josephson-linked grains versus field, with a peak at H = 0 reproduced by a random-orientation model; the central maximum is therefore not new. Oscillations are not mentioned in that abstract.

**Alternatives.** If present: the field step and remanent-field uncertainty (D-05), sample heating at 0.1 to 0.2 A, and the discrete grid of field labels; none is excluded.

**Standard practice.** An oscillation claim shows the data, with the noise level and the number of points per period, and the data in at least one repeat (P-9, P-20, P-22).

**Strongest reading.** Ic falls with field from a maximum near zero field in Fig. 18 (4 K); the oscillations cannot be assessed because the figure that shows them was not supplied.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: pp. 30-32 ("Ref. [XX]", "figure 26" not in the PDF); Figs 16-18
- **Would settle it:** the Ic(H) data with uncertainties on a fine field grid, from at least two samples.
- **Summary:** the figure showing the oscillations is not in the PDF.

### E-02: "attributed to quantum interference between coupled grains"

**Claim (verbatim).** "attributed to quantum interference between coupled grains" (Abstract, p. 1)

**Internal evidence.** Assume the oscillations are present. (1) Geometry. Flux quantisation with a period of 24 Oe corresponds to a loop area Phi0/dH = 8.6e-9 cm^2 = 0.86 um^2 (Eq. 59). The paper's SEM statistic is a mean grain diameter above 2.2 um (p. 6), i.e. a cross-section above 3.8 um^2 per grain, and the source histogram runs from 1 to 4 um (C-001). A loop through neighbouring grains would enclose several to ten um^2, which gives a period of about 2 to 5 Oe (I find 5.4 Oe for one grain cross-section of 3.8 um^2, and 1.8 to 2.1 Oe for a cell with 3.4 um spacing). To match 24 Oe the loop must be smaller than a single grain. The Conclusion (p. 33) gives <D_m> = 1.0475 um, a cross-section of 0.86 um^2 that equals the loop area, but that number is the one derived here from the 24 Oe period (E-09), it is not supported by the SEM histogram of the source (C-001; A-08), and p. 6 gives ">2.2 um" for the same quantity. The paper reconciles this by converting the area to a circle of 1.05 um diameter and calling it equal to the grain spacing (E-09), which is not the same quantity. (2) Two periods. The fitted function (Eq. 54) has its period set by zeta, a sample-scale parameter (R = 0.1 cm, the strip half-width; H1 = 15 Oe); zeta = 2.7 (R/lambda_c)/H1 with R/lambda = 1.5 gives 0.27 Oe^-1 and a period 2 pi/zeta of 23 Oe, so the 24 Oe is produced by the chosen ratio and H1 and the flux-quantum reading of Eqs. 57-62 is a second, grain-scale reading. The printed zeta approx 0.065 would give 97 Oe if in Oe^-1. R/lambda_c = 1.5 is called "obtained" but is assumed (E-08). (3) No test discriminates the interpretation: period against temperature, field orientation (only one orientation, perpendicular to the current, is described, p. 31), second composition, or junction size. (4) The model of Ref. [23] describes randomly oriented junctions, for which interference averages out to a peak and tail (C-003); periodic oscillations are not what the model predicts without the added fit (the paper itself, p. 25, describes the model as giving "a single peak in the current total criticism centered on" zero field, plus a finite contribution from randomly oriented paths at high fields).

**Literature.** C-002 and C-003 (abstracts): Josephson-coupled grain assemblies and "peculiar quantum interference properties"; they do not give a period for a grain network of this geometry. The full text of [23] was not reached.

**Alternatives.** Critical-state effects in a finite strip; a distribution of weak-link strengths with field-dependent percolation; heating; field-step artefacts (none excluded).

**Standard practice.** Period compared with an independently measured loop area and its scaling (P-23, P-6, P-7, P-11).

**Strongest reading.** If the oscillations are present, a period of 24 Oe corresponds to a loop area of 0.86 um^2, which is smaller than a grain cross-section given by the paper's own SEM statistic; the interference interpretation is not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: pp. 6, 31-33 (Eqs. 48-62); C-001; C-003
- **Would settle it:** period of the oscillations versus temperature, field angle and composition, with the grain statistics measured on the same sample.
- **Summary:** the period implies a loop smaller than a grain, and the same period also follows from a chosen model parameter.

### E-03: Flux gradients "destroy phase coherence and randomize the phase"

**Claim (verbatim).** "At higher fields, magnetic flux gradients destroy phase coherence and randomize the phase" (Abstract, p. 1; Conclusion p. 33)

**Internal evidence.** No measurement of the phase or of flux gradients is shown. The damping of the oscillations is a property of the fitted form (Eq. 45: the factor 1/gamma_s sin gamma_s decays as H grows); the model is stated valid for H < H1 = Hc1 (p. 29) but H1 is 15 Oe (p. 31) and the fit runs to 199 Oe (H/H1 about 13). The field at which the oscillations "dampen completely" is taken as exactly Hc2J = 199.25 Oe, measured at 2 K, while the Ic data are at 4 K (Ic(0) = 156 mA is the 4 K value of Fig. 18) and the paper's own value of the low-field boundary at 4 K is 15 Oe against 99.93 Oe at 2 K, so the temperature dependence of Hc2J would be large and is not accounted for. The loss of oscillations at higher fields is also what a distribution of loop areas or junction orientations does with no change in the order-parameter phase.

**Literature.** C-003: the random-orientation model reproduces a monotonic peak and tail; no phase-randomisation measurement.

**Alternatives.** Dephasing by a distribution of loop areas; flux penetration into grains above Hc1; reduction of weak-link critical currents; heating.

**Standard practice.** A statement on phase would rest on a measured coherence indicator (for example the temperature or field dependence of the junction Ic or noise), not on a fit (P-7, P-13).

**Strongest reading.** The oscillation amplitude in the fitted form decays with field; that this reflects phase randomisation by flux gradients is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-01, E-05
- **Basis:** paper: p. 29 (H < H1 = Hc1); p. 31 (H1 = 15 Oe at 4 K); p. 32 (damping at Hc2J = 199.25 Oe)
- **Would settle it:** Ic(H) at several temperatures showing the damping field scale with Hc2J(T), and an independent measure of coherence.
- **Summary:** phase randomisation is inferred from a fitted decay applied outside the model's stated range.

### E-04: "unprecedented result for this type of arrangement"

**Claim (verbatim).** "which is unprecedented result for this type of arrangement threedimensional superconducting grains dispersed in normal matrix" (p. 25)

**Internal evidence.** Asserted. The paper cites, as [23(d)], a 1978 work titled "Interference quantique dans un supraconducteur granulaire: coherence et percolation" and, as [23(e)], a 1980 work on critical currents of a randomly oriented 3D assembly of point contacts, without comparing with them.

**Literature.** C-003 (abstract of [23e]): critical currents of an assembly of about 10^6 Josephson-linked grains measured as a function of field and compared with a model with phase coherence, the peak at H = 0 reproduced. C-002 (abstract of [23c]): such assemblies "possess peculiar quantum interference properties". Whether oscillations in Ic(H) were observed earlier is not stated in either abstract, and the full texts were not reached; so priority for the oscillations specifically is not settled, and the central maximum is not new.

**Alternatives.** Not applicable.

**Standard practice.** A priority claim cites and compares with the closest earlier experiments (P-11).

**Strongest reading.** The novelty of the central maximum and tail is excluded by the paper's own reference [23(e)]; priority for oscillations is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: p. 25; refs [23(d)], [23(e)]; C-002; C-003
- **Would settle it:** a comparison with the full texts of [23(d)] and [23(e)].
- **Summary:** priority is asserted without comparison with earlier work the paper itself cites.

### E-05: Results "correlated and described by an effective-medium theory"

**Claim (verbatim).** "Magnetic and transport results are correlated and described by an effective-medium theory for superconducting grains in a normal matrix under magnetic field and current, supporting a three-dimensional Josephson junction array in a Cu matrix." (Abstract, p. 1)

**Internal evidence.** The model (Eqs. 38-46) was used for one quantity, Ic(H); the comparison is the missing figure (E-07). The text says the fit with the derived exponent 1/2 (Eq. 54) shows small oscillations and that for the exponent 2 (Eq. 55, not the model) "we can see the oscillations ... in greater amplitude ... with excellent agreement" (p. 32). The "correlation" with magnetization is made through H1 (15 Oe, 4 K), Hc1J (99.93 Oe, 2 K) and Hc2J (199.25 Oe, 2 K), at mixed temperatures. M(T), chi(T), M(H) and R(T) are not described by the theory at all. What the magnetization shows (B-01, B-07) is the qualitative signature of weakly coupled grains, which is the class of system the model is for (C-002).

**Literature.** C-002 and C-003 (abstracts): the model concerns Josephson-coupled grains of diameter above the coherence length and random orientation.

**Alternatives.** Any weak-link granular model gives a central peak in Ic(H); agreement with a peak does not single out this model.

**Standard practice.** A model test fits all free parameters on one dataset and predicts another, with uncertainties (P-12, P-20).

**Strongest reading.** The magnetization is qualitatively that of weakly coupled grains in a normal matrix; a quantitative description of Ic(H) by the model is not shown in this paper.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01, E-07
- **Basis:** paper: pp. 29-32; Figs 1-13; C-002
- **Would settle it:** the Ic(H) data with the model curve and its parameters fixed from independent measurements.
- **Summary:** the qualitative granular picture holds; the quantitative description is not shown and uses a modified exponent.

### E-06: Agreement "without any change or mathematical adjustment"

**Claim (verbatim).** "we can relate the inductive and magnetotransport measurements to explain our results without any change or mathematical adjustment" (p. 29)

**Check.** On pp. 31-32 the paper (i) takes H1 = 15 Oe from an M(H) at 4 K; (ii) sets R/lambda_c = 1.5 by assumption, then derives lambda_j from it (Eqs. 48-52); (iii) rewrites Eq. 54 with the exponent 2 in place of the model's 1/2 "we can see the oscillations of current with the magnetic field in greater amplitude" (Eq. 55). The last is a change to the model and the first two are parameter choices. The claim is contradicted by the text two pages later.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-07
- **Basis:** paper: p. 29 versus pp. 31-32 (Eqs. 48-55)
- **Would settle it:** a statement of every fitted and fixed parameter.
- **Summary:** the exponent of the model is changed from 1/2 to 2 and two parameters are chosen.

### E-07: "The adjustment performed through equation 55 satisfactorily follows" the data

**Claim (verbatim).** "The adjustment performed through equation 55 satisfactorily follows the behavior of our experimental measures." (p. 32)

**Check.** The comparison is in the missing figure. The fitted function is Eq. 55 (exponent 2), not the derived Eq. 54; free choices are Ic(0) = 156 mA, H1, zeta (through R/lambda) and the exponent. No fit quality, uncertainties or residuals are given. Nothing in the paper can be used to judge the agreement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: pp. 30-32 (figure not supplied)
- **Would settle it:** the figure with data, fit and residuals, and the parameter list.
- **Summary:** the comparison figure is not in the PDF.

### E-08: R/lambda approx 1.5 "typical for granular superconductors"

**Claim (verbatim).** "value considered to be typical forgranular superconductors (mainly based on Nb grain)" (p. 31)

**Check.** No source is given. R is the half-width of the strip (0.1 cm) and lambda_j = 0.06 cm is derived from the ratio itself (Eqs. 50-52); a ratio of sample half-width to a Josephson penetration depth is a property of a sample size and coupling strength, not of a class of materials. Circular, and a macroscopic 0.6 mm length scale is not what a grain-scale interference reading implies.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-07
- **Basis:** paper: p. 31, Eqs. 48-52
- **Would settle it:** a source for typical R/lambda_c values and an independent measurement of lambda_c.
- **Summary:** the "typical" ratio has no source and is a chosen parameter.

### E-09: "excellent agreement" with the SEM distance

**Claim (verbatim).** "it's at excellent agreement with the results measured for this distance in the scanning electron microscopy experiments" (pp. 32-33)

**Internal evidence.** The arithmetic of Eqs. 59-62 is right in substance: a = 2.0678e-7/24 = 8.6e-9 cm^2, R = sqrt(a/pi) = 0.524 um, d = 2R = 1.047 um (Eq. 61 prints "0.52368e-5 m", a power-of-ten slip, and omits the square root). Problems: (i) three different quantities are equated: the diameter of a circular loop area (d), the SEM distance between grains (d_m = 1.20 um, p. 6) and, in the Conclusion, the precipitate diameter <D_m> = 1.0475 um (A-08); (ii) 1.047 against 1.20 um is a 13 % difference, called "excellent", with no uncertainty on 24 Oe (given to two figures); (iii) the SEM grain size is above 2.2 um (p. 6; C-001: mean about 2 um), for which E-02 shows a period of a few Oe; (iv) 1.0475 um appears in the Conclusion of Ref. [16] (C-001) as the SEM mean diameter, while that paper's histogram gives 2.2 um; a value derived from ΔH quoted to two figures would not match an independent SEM value to five figures.

**Verdict note (Phase 7).** Numerically the two lengths do differ by only 13 %, so the paper's own numbers do not contradict the sentence as a statement of closeness; what fails is the step that treats the agreement as a confirmation, because unlike quantities are compared. The verdict is therefore Unsupported, not Contradicted.

**Literature.** C-001.

**Alternatives.** Not applicable.

**Standard practice.** The comparison is between the same physical quantities, with uncertainties (P-3, P-4, P-23).

**Strongest reading.** A period of 24 Oe corresponds to a circular area of 1.05 um diameter, of the same order as the SEM spacing between grains; this is neither an independent confirmation nor consistent with the grain size the paper reports.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01, A-03, A-08
- **Basis:** paper: p. 6 (D_m > 2.2 um); paper: pp. 32-33 (Eqs. 59-62, Conclusion); C-001
- **Would settle it:** loop-area statistics of grain triplets from SEM on the sample measured, and the measured period with its uncertainty.
- **Summary:** the "agreement" equates a loop diameter, a spacing and a grain diameter, and the grain size reported by the paper's own SEM gives a period of a few Oe.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 5 Unsupported, 1 Contradicted, 2 Cannot Evaluate (E-01, E-07)
- Claims that other groups depend on: E-01 (for E-02 to E-09)
- Registry changes made in this phase: none
