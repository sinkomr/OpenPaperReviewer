# Group F: Ginzburg-Landau theory

### F-01: Symmetry of the GL expansion

**Check.** Under C3 with field along z there is no invariant linear in in-plane q, while q_x^3 - 3 q_x q_y^2 is invariant. [C-004] derives this term for gated MoS2. Strain or disorder that breaks C3 would relax the prohibition in a real device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (1), (2); C-004
- **Summary:** C3 symmetry excludes an in-plane vector term from Bz and allows the trigonal cubic harmonic; prior GL work has the same term.

### F-02: Minimized free energy

**Check.** With f = a|D|^2 + beta|D|^4, the minimum is at |D|^2 = -a/(2 beta), f_min = -a^2/(4 beta), for a < 0. Then I is proportional to -a a'(q); expanding reproduces Eq. (3) to first order in alpha3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eq. (1)
- **Would settle it:** Correct the factor.
- **Summary:** The correct result is -alpha^2/(4 beta); the factor drops out of the proportionality in Eq. (3).

### F-03: Nonreciprocity without finite momentum

**Check.** There is no linear term, so q = 0 is a local minimum. Recomputing Eq. (3): extrema at q^2 = -alpha0/(3 alpha2) give eta = alpha3 sqrt(|alpha0|)/(sqrt(3) alpha2^(3/2)) to first order, which is nonzero.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (1), (3)
- **Summary:** Follows from the model: q = 0 stays stationary and the two extrema of I(q) differ in magnitude.

### F-04: The measured SDE originates from the cubic term

**Claim (verbatim).** "the SDE originates from the leading symmetry-allowed cubic term odd in Cooper-pair momentum" (Abstract)

**Internal evidence.** The theory is a symmetry expansion with no coefficient values; Fig. 4(d) is schematic in arbitrary units. Eq. (2) gives eta proportional to Beff = B + Bprox. The data peak within about 10 mT and fall towards zero by 40 to 50 mT (ten times these values on the Fig. 2(a) axis), where |Beff| is several times larger and far below any depairing scale. The model has nothing that does this.

**Size (reviewer's estimate).** At compensation, Bprox is equivalent to about 2 to 4 mT on the Fig. 2(c) axis, or 20 to 40 mT on that of Fig. 2(a). For g = 2 the Zeeman energy is mu_B B = 0.06 meV/T x 0.004 to 0.04 T = 0.2 to 2 micro-eV, against k_B Tc = 0.56 meV: a ratio of about 4 x 10^-4 to 4 x 10^-3. A spin-driven eta of order (mu_B B / k_B Tc) times a warping factor below one is then a few times 10^-3 or less, against 0.15 to 0.45 measured. This assumes the effective field acts as a Zeeman field of the compensating size; a much larger exchange field would contradict compensation at these external fields.

**Literature.** Orbital edge and Meissner effects give large eta at such fields [C-003]; NbSe2's Bz diode is reported without a magnet [C-002].

**Defence.** With no linear term, an intrinsic diode from a uniform out-of-plane field must start at the cubic term. That helps only if extrinsic mechanisms are excluded, which rests on the unsupplied supplement (D-01, D-03).

**Alternatives.** Those orbital mechanisms; cos 3 theta is not tested and the crystal orientation is not given.

**Strongest reading.** The cubic term is symmetry-allowed; that it causes the measured effect is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Eq. (2), Fig. 2(c); C-002; C-003
- **Would settle it:** Angular (cos 3 theta) and field dependence compared with a calculation that uses measured or ab initio parameters.
- **Summary:** No quantitative or directional test is made; the linear-in-Beff coefficient does not give the measured field dependence, and the size is not estimated.

### F-05: A distinct mechanism

**Claim (verbatim).** "Our results reveal a distinct mechanism for nonreciprocal superconductivity" (Abstract)

**Literature.** [C-004] writes the GL free energy of a gated TMD with a term proportional to B (q_x^3 - 3 q_x q_y^2) from trigonal warping and Zeeman/spin-orbit splitting, and attributes nonreciprocal current to the third-order momentum term. [C-002] reports an out-of-plane-field supercurrent diode in few-layer NbSe2 attributed to valley-Zeeman spin-orbit physics. The new element here would be a proximity field as the source of Bz, and that is itself not established (E-06).

**Alternatives.** [C-004] treats fluctuation transport above Tc, not critical current, so a narrower novelty (the same term applied to depairing current with a proximity field) remains possible.

**Defence.** p.5 sets the non-helical cubic-momentum depairing diode apart from the helical, finite-momentum one, and Eqs. (1) and (3) support that distinction (F-03). This survives as a theoretical proposal.

**Strongest reading.** The model proposes a non-helical depairing mechanism distinct from the helical one, built on a symmetry term already known; that it operates here is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-04
- **Basis:** paper: Eqs. (1)-(3); C-004; C-002
- **Would settle it:** State what differs from [3], for example the exchange-field origin of Bz.
- **Summary:** A non-helical model mechanism is proposed; its cubic term was derived in earlier cited work, and it is not shown to operate here.

### F-06: Earlier sign-reversal theory is for Rashba

**Check.** [C-012] and [C-013] (preprints read) treat Rashba superconductors under field and find sign reversals. The statement is limited to these two works.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-012; C-013
- **Summary:** Both cited theories are Rashba models with field-induced sign changes.

### F-07: Oscillatory SDE from valley polarization

**Check.** [C-011] computes a Josephson diode effect from valley polarization and trigonal warping, with sign changes as parameters of the junction vary. No oscillation of the diode efficiency in magnetic field was found in the text. The published version was not opened.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-011
- **Would settle it:** Point to the oscillation in [45] or cite the intended source.
- **Summary:** The cited paper (preprint read) is a Josephson-junction theory of valley polarization and warping; it does not propose a field-oscillatory SDE.

## Group F summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
