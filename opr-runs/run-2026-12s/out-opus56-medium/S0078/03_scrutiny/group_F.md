# Group F: Integration and significance

### F-01: A framework connecting plasma conditions to functionality

**Claim (verbatim).** "we establish a multiscale framework connecting plasma-defined deposition conditions to macroscopic device functionality" (Abstract; Sec. IV)

**Internal evidence.** Two chains are presented. The reverse chain runs from I–V curves to an assigned vacancy density. The forward chain runs from one plasma condition to MD defect maps. They are meant to meet at the vacancy density. The meeting point is a sentence about overlapping ranges (E-05). Following the forward chain to the wafer does not give the reconstructed landscape (E-06). No device behaviour is predicted from a plasma condition, and no output of the forward chain enters the device model.

**Literature.** Ref. [32] took its vacancy scale with reference to this paper's result, so the device model does not provide an independent anchor [C-001].

**Alternatives.** The yields can be described by an empirical map of position, power and time without either simulation chain.

**Standard practice.** Close the loop at least once: predict yields for a condition from the forward chain and compare (P-7, P-9).

**Strongest reading.** The paper assembles the parts of such a framework: a large yield data set, a device model that yields all the curve shapes, a self-consistent reactor model and an MD defect map. The connection between them is proposed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-06, E-06
- **Basis:** paper: Figs. 3, 6b, 7, 8; paper: Sec. II C, p. 14; C-001
- **Would settle it:** a forward prediction of regime yields at one new power or radius, made before measuring it
- **Summary:** The components are built, but the forward and reverse chains meet only in overlapping density ranges and no device property is predicted from a plasma condition.

### F-02: The probabilistic cascade

**Claim (verbatim).** "but from a probabilistic cascade spanning defect formation, defect-state evolution, and functional-regime emergence" (Abstract; Secs. III, IV)

**Internal evidence.** The last step is supported: regime occupation is a distribution that shifts with process settings (Fig. 5). The earlier steps are not shown to be probabilistic or to form a cascade. The plasma and MD results are single deterministic maps with no distribution. "Defect-state evolution" is neither measured nor simulated in time. The reconstructed state is a weighted average of the regime yields, so it cannot be a separate stage between process and regime.

**Literature.** Variability from local defects is widely accepted for oxide switching, and the paper cites it as such.

**Alternatives.** Unrecorded process variation acting directly on the devices (B-02) gives the same yield distributions.

**Standard practice.** Show the distribution at each stage and that it carries the next (P-9, P-10).

**Strongest reading.** Process settings shift the probabilities of the seven regimes. The intermediate stages are a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-06, E-06
- **Basis:** paper: Figs. 5 to 8; paper: Sec. II B, pp. 9–10
- **Would settle it:** measured defect or composition distributions on the same wafers whose regime maps are known
- **Summary:** Process settings shift regime probabilities, but the intermediate defect stages are deterministic maps or are computed back from the yields.

### F-03: Behaviour as an ensemble response

**Claim (verbatim).** "macroscopic switching behavior is argued to arise from ensemble integration across spatially heterogeneous subdomains" (Abstract; Sec. III, p. 17)

**Internal evidence.** An argument, and worded as one. Device areas of 100–2500 µm² are far larger than any plausible defect correlation length, so many local regions conduct in parallel. The device model is one-dimensional and contains no lateral subdomains, so it does not test the picture.

**Literature.** Ref. [31] describes, for the heat-treated version of this stack, bias "progressively recruiting previously inactive, high-resistance Cu-PC pathways into a parallel conduction ensemble" [C-003]. That supports the picture for gradual switching. For abrupt and resistive devices, ref. [32] assumes filament-type switching [C-001], where one path dominates.

**Alternatives.** A single dominant path, which the paper itself allows for high-defect regions (p. 17).

**Standard practice.** Area scaling per regime, or conductive AFM (P-8).

**Strongest reading.** Plausible for the interface-type regimes, with support from ref. [31]; not established for the abrupt and resistive ones.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 17; C-001; C-003
- **Would settle it:** current against area for each of the seven regimes separately
- **Summary:** A reasonable picture for interface-type regimes, backed by ref. [31], but untested here and doubtful for the filament-type regimes.

### F-04: Ensemble integration as the explanation of large-area variability

**Claim (verbatim).** "providing a physical explanation for the pronounced variability of large-area devices" (Abstract; Sec. III, pp. 17–18)

**Internal evidence.** An argument with no calculation. Taken literally it points the wrong way. If a device sums the response of N independent local regions, the relative spread between nominally equal devices falls as 1/√N.

- With 10 nm regions, a 100 µm² device has N = 100 × 10⁻¹² m² / (10 × 10⁻⁹ m)² = 10⁶, and a spread of about 0.1 % of the local one.
- With the Cu "pancakes" as regions, at 0.30 µm⁻² [C-001], N = 30 at 100 µm² and 750 at 2500 µm². The spread is about 18 % and 4 %.

So averaging makes large devices alike. In the second case it would also make small devices about five times more variable than large ones. The paper reports the opposite pattern: neighbouring points fall into regimes as different as capacitive and resistive (Fig. S2 a, whose grid may be partly interpolated), and area has almost no effect on the yields (Fig. 9, about 1 %).

**Literature.** The 1/√N result is elementary statistics; the pancake density is from ref. [32] [C-001].

**Alternatives.** Two explanations fit better. (1) Properties that vary between devices or across the wafer but are uniform within a device: thickness, composition, Cu dose, run conditions. The centimetre-sized domains of Fig. S2 c and f are of this kind. (2) One extreme weak spot per device sets the regime. That is the opposite of ensemble integration, and it would normally depend on area. The paper mentions such regions (p. 17) but does not test their area dependence.

**Standard practice.** Compare the spread between adjacent devices as a function of area (P-8, P-9).

**Strongest reading.** Heterogeneity between devices causes the variability. Integration over subdomains within a device reduces it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. III, pp. 17–18; paper: Figs. 9, S2; C-001
- **Would settle it:** regime entropy and current spread of adjacent devices against device area from 100 to 2500 µm², which the existing data set should already contain
- **Summary:** Summing over many independent subdomains reduces device-to-device spread as 1/√N, so it cannot by itself explain large variability; the data show no area dependence either.

### F-05: Smaller devices would be more deterministic

**Claim (verbatim).** "scaling toward smaller active volumes is expected to reduce ensemble averaging and promote more deterministic functional specialization" (Sec. III, p. 18)

**Internal evidence.** No data. Within the paper's own picture, less averaging means that each small device samples fewer local states. A single device may then show a purer type, but which type it shows becomes less predictable. For whoever fabricates devices, that is more variability. The sentence is worded as an expectation, and the Conclusion (Sec. IV, pp. 18–19) does not use it, so its correction leaves the conclusions standing.

**Literature.** None cited.

**Alternatives.** Follows from F-04.

**Standard practice.** Test on the smallest available area.

**Strongest reading.** Individual small devices might show less mixed behaviour, with a larger spread between devices.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 18
- **Would settle it:** regime statistics on devices below about 1 µm²
- **Summary:** Less averaging gives purer individual devices at best, and a larger spread between them, which is not more deterministic function.

### F-06: Smallest devices exceed the defect correlation length

**Check.** Fig. 9 shows a maximum yield change of about 1 % with area, and 10 µm is far above atomic or Cu-particle scales (about 100 nm). The inference is hedged and reasonable. Weak area dependence of the regime also fits an origin that is uniform within each device; see F-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Weak area dependence (about 1 % in Fig. 9) is compatible with the hedged inference, though it does not single it out.

### F-07: A framework for understanding and controlling variability

**Claim (verbatim).** "establish a physically grounded framework for understanding and controlling functional variability" (Abstract; Secs. III, IV)

**Internal evidence.** The yield maps are directly useful: they show which radius, power and time favour which regime. No control experiment is reported in which a predicted condition was made and the predicted yields found. The understanding rests on C-06, D-04 and E-06.

**Literature.** Not needed.

**Alternatives.** An empirical response surface gives the same practical guidance.

**Standard practice.** A validation wafer (P-10).

**Strongest reading.** An empirical guide to regime yields in this reactor, with a proposed physical interpretation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** F-01
- **Basis:** paper: Fig. 5; paper: Sec. III, p. 18; paper: Sec. IV
- **Would settle it:** one wafer made at a condition chosen from the framework, with predicted and measured yields
- **Summary:** The yield maps can guide process choices empirically, but control is not demonstrated and the physical grounding is not established.

## Group F summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-03
- Registry changes made in this phase: none
- Changed in Phase 7: F-05 severity from Major to Minor
