# Recurrent differences and bounded gaps

Fahd AfwAllah · 21 December 2026

[Research note and proofs](proof.md) · [Reproducible checks](check.py) · [Research log in Spanish](RESEARCH.md)

[Erdős problem 332](https://erdosproblemaday.com/problem/332) asks when the positive differences appearing infinitely often in a set of integers have bounded gaps. This is a proposed answer to the stated question, pending external assessment. The [original page 50](https://mathweb.ucsd.edu/~ronspubs/80_11_number_theory.pdf#page=46) also asks about finite intersections, treated throughout the note.

### What the note proves

* **Theorem 1** gives an equivalence using the loss in cardinality of finite sumsets. If the criterion fails, every admissible finite Sidon seed extends to an infinite set realizing each missing distance exactly once.
* **Theorem 5** gives a direct sufficient condition for sparse sets. It uses near-full occupancy of translates of finite subset sums and includes sharp counterexamples using ternary digits.
* **Theorem 7** allows a dense finite model in which each pair can be shifted forward separately into the given set. A linear number of exceptional pairs is allowed. Every superlinear allowance can fail even to give one recurrent difference.
* **Theorem 4** concerns prescribed multiplicities on thick sets. Earlier work and the scope of the claims are discussed in §7.

### Reproduce the finite tests

Use Python 3.10 or later with the standard library from the repository root.

```sh
python3 check.py > actual.txt
diff -u checks.txt actual.txt
```

The script checks counting identities, finite stages of the constructions, nonmonotone growth constraints, signed subset sums and counterexamples. These computations are additional error checks. The proofs do not rely on their output.

### Review and disclosure

The user requested publication under the name above. OpenAI Codex (GPT-6) and its research and review agents developed the arguments, wrote the note and code, searched the literature and ran the checks. Two agents independently reviewed the mathematical arguments. No human review, formal verification, priority determination or community acceptance is claimed.
