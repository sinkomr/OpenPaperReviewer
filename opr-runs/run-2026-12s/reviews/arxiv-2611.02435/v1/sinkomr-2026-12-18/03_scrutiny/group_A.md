# Group A: Model, circuit design and the loss mapping

Method note for this group. The Supplemental Material (SM) is not available, so I rebuilt the model from Fig. 1(a) and Eq. (1) (my own reconstruction of the bond pattern: t2 bonds a–b, d–c, h–g, e–f; t1 bonds b–f, c–g, f–g and −t1 on b–c in the square; a blue plaquette of the outer sites a, e, d, h joined across cells by t1, t1, −t1, t1) and diagonalised H(k) = H0(k) − iγ̄ Pin. The reconstruction reproduces the paper's threshold γ̄c = 2√(λ²−2) to the printed precision, which supports the bond pattern. Calculations are marked "calculation" below; they are the reviewer's, not the paper's.

### A-01: Hermitian transition at λc = √2

**Check.** Calculation: at k = 0, γ̄ = 0, the eigenvalues are ±(λ−√2) and ±(λ+√2) (each doubly degenerate; for λ = 10: ±8.586, ±11.414), so the bulk gap closes at λ = √2 and is open (width 2×8.59 t1) at λ = 10, as the abstract's "gapped trivial insulator" requires. Which side is the quadrupole phase depends on the Wilson-loop index (SM S2, not supplied); it agrees with the data (corner response at λ = 0.1 in Fig. 4(a), none at λ = 10 in Fig. 4(b)). Standard BBH-type result [15, 16].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Gap closure at λ = √2 reproduced independently; the phase labels rest on SM Wilson loops that were not available, but fit the data.

### A-02: Loss-driven transition with closure and reopening of the real line gap

**Claim (verbatim).** "Band spectra and biorthogonal nested Wilson loops identify a loss-driven topological transition accompanied by closure and reopening of the real line gap." (Abstract)

**Internal evidence.** Fig. 1(b) shows the phase diagram and the analytic boundary. The spectra and the Wilson loops are in SM S2 and S3, which were not supplied, so the index itself could not be checked. Calculation: at k = 0 the real parts of the eigenvalues are ±(√(λ²−γ̄²/4) ± √2) for γ̄ < 2λ, so the real line gap at Re ε = 0 closes when √(λ²−γ̄²/4) = √2, that is at γ̄c = 2√(λ²−2) (19.80 at λ = 10), and for γ̄ ≥ 2λ the real parts sit at ±√2 for every γ̄ (checked up to γ̄ = 2300). Closure at Γ and reopening are therefore reproduced. For γ̄ ≫ λ the four lossy sites per cell are clamped to ground; the retained sites form disconnected π-flux plaquettes (flat bands at ±√2) and the corner site has a single bond to a clamped neighbour, which leaves an isolated zero mode (Im ε = −λ²/γ̄). That is the Benalcazar–Bernevig–Hughes atomic limit of the quadrupole phase [C-005], consistent with q_xy = 1. The transition is a calculation: nothing in the paper measures it (see F-01).

**Literature.** The mechanism (staggered on-site loss turning a Hermitian trivial phase into a corner-state phase through gap closing at a critical strength) is in Luo and Zhang [C-002]: "the bulk energy gap closes at |γ| = γc, where a topological phase transition occurs".

**Alternatives.** None apply to a calculation; the open point is whether the index assignment is the Wilson-loop result, which could not be checked.

**Standard practice.** A transition claim of this kind needs the spectrum and an invariant; both are in the SM (P-2).

**Strongest reading.** For the model of Eq. (1), the bulk real line gap closes at γ̄c = 2√(λ²−2) and reopens, with the quadrupole index changing from 0 to 1 as stated. The abstract's wording, placed among experimental results, could be read as a measured transition; it is computed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 1(b); C-002; C-005
- **Summary:** Gap closure and reopening at γ̄c reproduced independently; the index change was not computed here and its SM evidence was not supplied.

### A-03: Threshold formula and value at λ = 10

**Claim (verbatim).** "For fixed λ > √2, patterned loss drives the gapped trivial insulator into the quadrupole phase at γ̄c = 2√(λ²−2). … At the experimental coupling ratio λ = 10, the threshold is γ̄c ≃ 19.8." (p. 2)

**Internal evidence.** Calculation: 2√(10²−2) = 2√98 = 19.80 ✓. The closed form follows from the eigenvalues in A-02 (units: γ̄ and λ dimensionless). The dashed curve in Fig. 1(b) reads about 2.8 at λ = 2 and about 24 at λ = 12, matching 2√2 = 2.83 and 2√142 = 23.8 (reading ± 5 %). The phase label beyond the gap closing rests on the SM index (A-02).

**Literature.** [C-002] gives the same mechanism for a different lattice.

**Alternatives.** Not applicable (calculation).

**Standard practice.** An analytic boundary checked against numerics; the simulated diamonds in Fig. 1(b) lie within about 10–30 % of the curve, but those are corner-response thresholds, not the bulk boundary (see D-04).

**Strongest reading.** The bulk gap-closing threshold is γ̄c = 2√(λ²−2); the quadrupole label above it is the authors' index result.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 1(b)
- **Summary:** Formula and 19.8 reproduced; phase label above threshold relies on SM Wilson loops not supplied.

### A-04: Circuit mapping and the loss normalisation

**Check.** Calculation: with Eq. (2), J(ωc) = iωc C1 H/t1, and H containing −iγ Pin, the loss term is iωc C1(−iγ̄) Pin = ωc C1 γ̄ Pin. Setting this equal to the grounding admittance Pin/R gives γ̄ = 1/(ωc R C1), dimensionless as required. The mapping holds at ωc only (stated). The matching conditions that make the diagonal vanish at every node, boundary nodes included (checklist P-24, as in Imhof et al. [C-001]), are in SM S4 and could not be checked; Fig. 2(b) shows grounding inductors L1 and L2 but the main text gives no L2 value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The algebra and units check; boundary-node compensation (SM S4) was not available.

### A-05: Loss added with the couplings fixed

**Check.** The loss enters only as resistors from nodes b, c, f, g to ground; the capacitor/inductor network is the same physical board, measured before (Fig. 4(b)) and after (Figs. 3, 4(d)) the resistors were connected (p. 3–4). Parasitic series resistances are always present (LTspice uses 10 mΩ per component); calculation: the loss they add per bond is about ωC1·(ωC1·Rser) = 0.0645 S × 6.5×10⁻⁴ ≈ 4×10⁻⁵ S, i.e. an effective γ̄ of order 10⁻³, six orders below the patterned loss (the paper's η = 10⁻³ is of this size). The reactive couplings are within 4 % of nominal (stated).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Same board before and after adding resistors; reactive network unchanged within stated tolerances.

### A-06: Design frequency and nominal loss

**Check.** Calculation: ωc = [(2C1+C2)L1]^(−1/2) = (120 nF × 200 nH)^(−1/2) = 6.455×10⁶ rad/s, fc = 1.0273 MHz ✓; for the LC board (210 nF × 200 nH) fc = 0.7766 MHz ✓ (0.777). γ̄ = 1/(ωc R C1) = 1/(6.455×10⁶ × 6.61×10⁻³ × 10⁻⁸) = 2344 at fc and 2293 at fref = 1.05 MHz, both 2.3×10³ ✓; for R = 100 mΩ, 155 at fc and 152 at fref (1.5×10² as printed, at fref ✓). Ratio to threshold: 2344/19.8 = 118. The critical grounding resistance is R_c = 1/(ωc C1 γ̄c) = 1/(0.06455 S × 19.8) = 0.78 Ω, so both resistor values are far below R_c. The value of R itself is discussed under C-01; the statement that the loss is a component-based estimate is made by the paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Frequencies and γ̄ recomputed from the printed component values; both resistances lie well below the critical 0.78 Ω.

## Group A summary

- Verdicts: 6 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03, A-04, A-06
- Registry changes made in this phase: none
