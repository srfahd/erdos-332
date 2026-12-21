# Submission record

Erdős Problem a Day acknowledged receipt of the [problem 332](https://erdosproblemaday.com/problem/332) submission on 21 December 2026. Its reference is **qvnjdv**. The site placed it in the queue. The [prospective page](https://erdosproblemaday.com/submission/qvnjdv) may be unavailable until the site publishes a verdict.

The category selected was “I think this settles the problem as stated”. The submitting name was Fahd AfwAllah. Consent to publish was given. The contact email is omitted here.

## Links sent

* [Proof](https://github.com/srfahd/erdos-332/blob/e89eb7126e2b287cdd64a074e3b19d2059a765ac/proof.md)
* [Finite checks](https://github.com/srfahd/erdos-332/blob/e89eb7126e2b287cdd64a074e3b19d2059a765ac/check.py)
* [Repository](https://github.com/srfahd/erdos-332)

## Text sent

Proposed answer to the stated bounded-gaps question in Erdős #332, including the finite-intersection version on Erdős and Graham p. 50. For a set A of positive integers, D(A) consists of the positive distances occurring infinitely often between its elements. The question asks what conditions suffice for D(A) to have bounded gaps. It leaves the choice of hypotheses to mathematical judgment. I am asking you to assess this as an answer to that question, with no assertion of acceptance or priority.

The most direct sufficient hypotheses are in §§5–6 of the attached note.

Theorem 7. Suppose that for arbitrarily large N there is a subset B of [1,N] with at least δN points such that, with at most CN exceptions, every unordered pair in B admits some common nonnegative shift putting both elements in A. The shift may depend on the pair. Then D(A) has bounded gaps. The same holds for finite intersections when each input separately has the property. Positive upper Banach density suffices for this test, and examples with zero upper Banach density also pass. The linear order of the exception budget is sharp. For every h(N) tending to infinity, allowing Nh(N) exceptions permits D(A) empty even with B=[1,N].

The proof extracts a linear-sized independent set from the exception graph. For a fixed distance d outside D(A), the smaller endpoint of any pair of that distance in the independent set is bounded independently of N because its shift is forward. Counting unions bounds the size of any finite family of pairwise almost disjoint translates. Ramsey and maximality give the simultaneous conclusion. For sharpness put just one designated pair for each d at a height above all N with h(N)≤d and separate the pairs by growing gaps.

Theorem 5 gives a distinct, sharp sufficient condition via asymptotically full occupancy of translates of finite subset-sum patterns with w_(j+1) ≤ 2(w_1+...+w_j)+K. The common recurrent differences meet every K consecutive positive integers. A balanced ternary construction shows even a uniform fraction 1−ε can fail for every fixed ε>0.

Theorem 1 gives a necessary and sufficient finite sumset criterion. Its constructive direction extends every admissible finite Sidon seed to a packing with every permitted distance represented exactly once, control of the order of its paired gaps and arbitrary two-step growth. Theorem 4 treats prescribed multiplicities on thick supports.

Section 7 distinguishes the known packing argument, separated-pair realizations in your July report, recent results of Howe et al. on overlapping progressions, and earlier work on inverse difference problems. The elementary translation identity by itself is not claimed as new. The full mathematical arguments are in proof.md. Run python3 check.py to reproduce the additional finite checks in checks.txt. Neither the numerics nor the AI reviews constitute external verification.

## AI disclosure

OpenAI Codex (GPT-6) and research agents developed the proofs, searched for prior work, wrote the note and ran the Python checks. Two separate GPT-6 agents performed adversarial reviews. No human mathematical review or formal verification is claimed.
