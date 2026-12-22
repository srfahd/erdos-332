# A Sidon packing criterion for recurrent differences

Fahd AfwAllah · 21 December 2026 · revised 22 December 2026

AI-assisted research note for external review. The development and checks are described in [README.md](README.md).

**Status.** This note does not settle Erdős problem 332. The revision of 22 December 2026 follows an audit made with a different AI system, which also prepared this revision. The proofs of the earlier version are unchanged, but several statements about what they achieve were too strong and the account of earlier work was incomplete. Theorem 1 is a reformulation of the conclusion. Corollary 6 and Theorem 7 cover only sets $D(A)$ to which the classical theorem for sets of positive density, called the density theorem in §4, already applies. Much of the rest overlaps with earlier work. The remarks added in this revision and §7 make this precise. These remarks contain new arguments, written and checked with the system that made the audit.

## 1. Statement

Use $`\mathbb N=\{1,2,\ldots\}`$. The test sets $F,E,B$ in §§1–3 lie in $\mathbb N$. Auxiliary shifts in §§4–6 may be integers of either sign. An integer interval of length $k$ consists of $k$ integers. Let $A\subseteq\mathbb N$ and put

```math
D(A)=\{d\ge1:\left|\{a\in A:a+d\in A\}\right|=\infty\}.
```

[Erdős problem 332](https://www.erdosproblems.com/332) asks for sufficient conditions on $A$ for $D(A)$ to have bounded gaps. Theorem 1 restates the conclusion in terms of finite sumset cardinalities. It is an equivalent form of the syndeticity of $D(A)$, not an independent condition on $A$, as explained in the remark that follows it. Theorems 5 and 7 in §§5–6 are sufficient conditions stated as hypotheses on the input sets. Both apply to some sets of zero upper Banach density. Their exact scope and their overlap with earlier work are described in the remarks that follow them and in §7. We use positive differences throughout. For infinite $A$, syndeticity is equivalent to that of $`\{0\}\cup D(A)\cup(-D(A))`$ on the integers. Finite $A$ fail both tests.

A set is **syndetic** if it meets every interval of some fixed positive integer length. It is **thick** if it contains intervals of every finite length. A **Sidon set** here has distinct positive pair differences.

For $`F=\{b_1<\cdots<b_{2m}\}`$ put $g_j=b_{2j}-b_{2j-1}$ for $1\le j\le m$. Call $F$ a test of size $m$ if it is Sidon and

```math
g_{j+1}=g_j+1\qquad(1\le j<m).
```

For a finite set $F$ define its sumset deficit on $A$ at a positive integer $x$ by

```math
L_A(F,x)=|F|\,|A\cap[1,x]|- |F+(A\cap[1,x])|.
```

**Theorem 1.** The following conditions are equivalent.

1. $D(A)$ is syndetic.
2. For some $m\ge1$, every test $F$ of size $m$ satisfies $\sup_x L_A(F,x)=\infty$.
3. For every infinite Sidon set $`B=\{b_1<b_2<\cdots\}`$ satisfying the limit below, some finite initial segment $F$ of $B$ satisfies $\sup_x L_A(F,x)=\infty$.

```math
\lim_{m\to\infty}\frac{1}{m}\left|\{1\le j<m:g_{j+1}=g_j+1\}\right|=1.
```

All three remain equivalent if the tests in 2 and 3 are restricted by $b_{i+2}>H(b_i)$ for any one prescribed function $H:\mathbb N\to\mathbb N$. Here and below a condition on indices applies whenever the indices exist. For example $H(x)=2^{2^x}$ is allowed. Test configurations exist for every $m$, as follows also by taking $C=\mathbb N$ in Lemma 3 below.

There is a stronger alternative in the negative case. **Every** finite Sidon set $E$ with $\sup_x L_A(E,x)<\infty$ extends, as an initial segment, to a counterexample to 3 in which every positive integer outside $D(A)$ occurs as a difference exactly once. The growth restriction applies to each new element from index three on. It imposes no retroactive requirement on the seed.

These are statements about the cardinality of ordinary sumsets. The quantifiers are important. The bound on a finite deficit can depend on $F$, and no finite sampling of $A$ can certify unboundedness.

**Remark (Theorem 1 is a reformulation).** By Lemma 2 below, $\sup_x L_A(F,x)=\infty$ holds exactly when some positive difference of two elements of $F$ belongs to $D(A)$. So conditions 2 and 3 involve $A$ only through the set $D(A)$, and the proof in §2 uses nothing else. The equivalence holds for an arbitrary set $D\subseteq\mathbb N$ in place of $D(A)$, when unbounded deficit of $F$ is replaced by the property that two elements of $F$ have their difference in $D$. Every subset of $\mathbb N$ is $D(A)$ for some $A$, by separated pairs as in §4, or by the powers of two for the empty set. Hence Theorem 1 gives no condition on $A$ that can be verified without information on its recurrent differences. Deciding whether one test has unbounded deficit is deciding whether one of its differences is recurrent. This can be done without naming a recurrent difference. For positive upper Banach density in §4 and for the primes in §7 a packing bound is proved directly, and that bound yields the conclusion by the maximality step in the proof of Corollary 6. The theorem of Leth and the criterion on blocks, both discussed below, give bounded gaps directly. In none of these cases is Theorem 1 used. Nor does the size $m$ in condition 2 bound the gaps. If $`D(A)=\mathbb N\setminus[q,3q)`$ for an integer $q\ge1$, then $D(A)$ omits $2q$ consecutive integers, yet every test of size 2 has unbounded deficit, because one of its three consecutive gaps is less than $q$ or its diameter is at least $3q$. The content of §§1–3 beyond this translation lies in the constructions for the negative direction. For their antecedents see §7.

## 2. Finite intersections and proof

We give the proof for $A_1,\ldots,A_s$, $s\ge1$, treating the intersection asked about on [page 50 of Erdős and Graham](https://mathweb.ucsd.edu/~ronspubs/80_11_number_theory.pdf#page=46). Write $D=\bigcap_i D(A_i)$. Replace $L_A(F,x)$ in the theorem by

```math
L(F,x)=\sum_{\substack{u,v\in F\\u<v}}\min_{1\le i\le s} L_{A_i}(\{u,v\},x).
```

For $s=1$ the boundedness test agrees with that in Theorem 1. Indeed, a sum with $r\ge1$ representations contributes $r-1$ to the original deficit and $\binom r2$ to the pair sum, and $r\le |F|$. The empty set causes no difficulty.

**Lemma 2.** Let $C=\mathbb N\setminus D$ with $`\mathbb N=\{1,2,\ldots\}`$. Then $\sup_x L(F,x)<\infty$ iff every positive difference in $F$ belongs to $C$.

For $u<v$ the two-point deficit counts the pairs $a,a+(v-u)$ of $A_i$ in $[1,x]$. These counts increase weakly with $x$. Their minimum tends to infinity exactly when each does. The sum has finitely many terms, proving the lemma. Equivalently, for each pair of translates there is at least one $i$ for which they have finite intersection. That $i$ may depend on the pair.

**Lemma 3 (adding a pair).** Suppose $C$ is thick and $E$ is finite with positive differences in $C$. Given $d\in C$ and an arbitrary bound $R$, we may append $t,t+d$ so that every difference between a new and an old point belongs to $C$ and exceeds $\max(R,d,\operatorname{diam} E)$. Each such cross difference occurs at most twice. If $d$ is absent among the old differences, all cross differences are distinct.

Indeed, put $`M=\max(E\cup\{0\})`$. Choose an interval $[z,z+M+d]\subset C$ with $z>\max(0,R,d,M)$ and set $t=z+M$. Such an interval exists by taking a sufficiently long interval in $C$ and discarding an initial portion. The cross differences are $t-e,t+d-e$ for $e\in E$. Each list has distinct entries and a coincidence across lists requires two old points at distance $d$. This proves all assertions, with empty diameter taken as zero. By increasing $R$ we can impose the two-step growth condition at both new points, since their two predecessors at distance two in index are old.

**Proof of Theorem 1 and its intersection version.** If every interval of length $k$ meets $D$, the paired gaps of any test of size $k$ meet $D$. Lemma 2 proves 2. In an infinite test from 3 there must be arbitrarily long runs of consecutive unit increments. Otherwise a fixed positive proportion of the increments would fail. Thus a finite prefix already contains a pair with difference in $D$. This proves 3, also under any additional growth requirement.

Conversely, suppose $C$ is thick. To obtain a finite test, select an interval of $m$ consecutive values in $C$. Starting from the empty set, add a pair for each in increasing order by Lemma 3 with $R$ at least the last value of the interval. No later target in this interval can be an earlier cross difference. This gives a Sidon set with bounded deficit and refutes 2.

For 3 start with any finite Sidon seed $E$ allowed by Lemma 2. If its size is odd, append one point making fresh, distinct differences in $C$ larger than every old difference. The same interval argument as in Lemma 3, with just $t$, works and allows the growth bound. At stage $k=1,2,\ldots$ do the following.

* Append a pair realizing the least still missing member of $C$ by Lemma 3. This always exists since the current set is finite.
* Choose a interval of length $k$ in $C$ above the new diameter. Append $k$ pairs for its values in increasing order, keeping the cross differences above the whole interval at every step.

Every finite stage remains Sidon with all differences in $C$. Every $d\in C$ is eventually realized, since at each stage at least the least missing value becomes represented. Up to and including stage $k$ there are at most $2k+O_E(1)$ failed increments, including transitions between stages. Even at the start of stage $k$ there are at least $k(k-1)/2$ completed pairs. This proves the required limit for the full sequence. Lemma 2 gives bounded deficit on every finite prefix. The empty seed suffices to refute 3. This proves the extension statement as well. $\square$

## 3. Multiplicities in the obstruction

For a set $B$ of positive integers write $`r_B(d)=\left|\{b\in B:b+d\in B\}\right|`$ for $d>0$.

**Theorem 4.** For any thick $C$ and any $`f:C\to\{2,3,\ldots\}\cup\{\infty\}`$ there is an infinite $B$ with $r_B=f$ on $C$ and zero off $C$. Alternatively, for any $Q\subseteq C$ we can realize exactly $C$ as the set of positive differences and exactly $Q$ as the set of positive recurrent differences, with every other represented difference used at most twice. In both assertions we can require the unit-increment limit of Theorem 1 and arbitrary two-step growth. For finite targets the first assertion, without these two refinements, is a special case of a theorem of Erdős, Sárközy and Sós. See §7.

For the first assertion start empty. List the elements of $C$ in an infinite schedule visiting each infinitely often, for instance by concatenating its successive finite initial segments. At stage $k$ take the scheduled value $d$ and append a pair if its multiplicity is still below the target. Then append a block of $k$ pairs exactly as in the proof of Theorem 1, using fresh consecutive values above the current diameter. By Lemma 3 all cross differences are fresh at the step when created and each gets multiplicity at most two at that step. Only the internal difference of a scheduled pair can raise an already positive count. The targets are thus respected and eventually attained for finite targets, and the infinite ones are visited without bound. The same count of failed increments applies.

For the second assertion use the same schedule and append a scheduled pair if $d\in Q$ or if $d$ is still missing. A distance outside $Q$ can occur first as a cross difference of multiplicity at most two or as an internal difference of multiplicity one, and is never used again. The uniform bound two is best possible. If $`Q=\{q\}`$ choose two representations $(x,x+q)$ and $(y,y+q)$ with $y>x+q$. Then $y-x>q$ occurs twice. For $Q=\varnothing$ Theorem 1's construction gives multiplicity one. $\square$

## 4. Why cardinality alone misses some cases

The upper Banach density is the limit superior, as $L$ tends to infinity, of the maximal occupied fraction of an interval of $L$ consecutive positive integers. Positive upper Banach density of $A$ implies a uniform bound on the size of finite sets $F$ with bounded deficit. For example, take intervals of increasing lengths with density tending to $\delta>0$. Each fixed translate has the same limiting density along them. The pairwise intersections are finite, so $|F|\delta\le1$. A maximal such $F$ then shows, as in the proof of Corollary 6, that $D(A)$ is syndetic. This statement and its version for finite intersections, which is Corollary 6 with inputs of the first kind only, are called the density theorem below. Its sources are in §7.

For a contrasting example let $A$ be a union of pairs $x_n,x_n+d_n$, with every positive odd value visited infinitely often by $d_n$ and no even values visited. Choose $x_1=1$ and $x_{n+1}=2(x_n+d_n)+1$. The separations between blocks tend to infinity. Thus $D(A)$ is the odd numbers and arbitrarily many even translates have bounded deficit on every finite subfamily. Theorem 1 applies with $m=2$. This also shows that $A$ has zero upper Banach density by the preceding bound.

## 5. A direct condition in terms of finite subset sums

Here is a sufficient condition stated through the occupancy of finite patterns by the input sets. By the first remark after the proof of Theorem 5 it amounts to the presence of arbitrarily distant complete copies of the patterns. It applies even at zero upper Banach density. Both its density threshold and its growth threshold are sharp as uniform guarantees. The two steps of its proof were known, as explained in the same remark.

Let $w_1,w_2,\ldots$ be positive integers, $S_j=\sum_{i=1}^j w_i$, $S_0=0$, and $P_j$ the set of all subset sums of the first $j$ weights, including zero. We count distinct values. Assume that for an integer $K\ge1$,

```math
 w_{j+1}\le 2S_j+K\qquad(j\ge0).
```

**Theorem 5.** Suppose for each $i=1,\ldots,s$ there is a sequence $(n,x)$ with both coordinates tending to infinity and $|(x+P_n)\cap A_i|/|P_n|\to1$. The sequences of translates and indices may differ with $i$. Then $\bigcap_i D(A_i)$ meets every interval of $K$ consecutive positive integers.

*Proof.* Fix $j$ and $n>j$. Let $T$ be the set of subset sums of weights $j+1$ through $n$. Then $P_n=P_j+T$, so $|T|\ge |P_n|/|P_j|$. For any $u,v\in P_j$ with $u<v$, a missing point of $x+P_n$ rules out at most two choices of $t\in T$ for placing the pair $x+t+u,x+t+v$. Eventually fewer than $|P_n|/(2|P_j|)$ points are missing. Thus there is such a pair in $A_i$, with its smaller endpoint arbitrarily large. This proves that every positive difference in every $P_j$ belongs to the common recurrent set. The argument does not require distinct subset-sum representations.

Write $V_j=P_j-P_j$. It has endpoints $\pm S_j$ and successive gaps at most $K$ by induction from $`V_0=\{0\}`$. In fact $V_{j+1}$ is the union of the translates of $V_j$ by $-w_{j+1},0,w_{j+1}$. The gaps between consecutive hulls, when disjoint, are $w_{j+1}-2S_j\le K$. Where they overlap, the gaps cannot increase, since their endpoints are included. As $S_j\to\infty$ the result follows. $\square$

**Remark (equivalent form and antecedents).** The occupancy hypothesis on $A_i$ holds if and only if, for every $j$, the set $A_i$ contains translates $y+P_j$ with $y$ arbitrarily large. Indeed, with $T$ as in the proof, a missing point of $x+P_n$ lies in at most $|P_j|$ of the translates $x+t+P_j$, $t\in T$. So one of these translates lies in $A_i$ as soon as fewer than $|P_n|/|P_j|^2$ points are missing. Conversely such translates give occupancy one. The theorem is therefore about sets that contain arbitrarily distant copies of every $P_j$. Its hypothesis forces $`D(A_i)\supseteq(P-P)\cap\mathbb N`$ with $P=\bigcup_jP_j$, and for $K=1$ the conclusion is $\bigcap_iD(A_i)=\mathbb N$.

The two steps of the proof were known. That the differences of a finite pattern recurring arbitrarily far out are recurrent is the mechanism of Stewart and Tijdeman. It was stated as a sufficient condition for this problem, with a general template, in a public thread in September 2026. The bound on the gaps of each $V_j$ is the case $r=2$, $e=K-1$ of Theorem 2.1 of Bruno and O'Shea, applied to the first $j$ weights arranged in increasing order. This rearrangement preserves the weight condition. Indeed, let $u_1\le\cdots\le u_j$ be these weights in increasing order, let $m<j$, and let $w_i$ be the first weight in the original order outside a choice of the $m$ smallest. Then $u_{m+1}\le w_i\le 2S_{i-1}+K\le2(u_1+\cdots+u_m)+K$. References are in §7.

**Remark (relation to a criterion on finite blocks).** In the note of Creadore cited in §7, in the case of a constant allowance $K$, a point is a block, and two blocks $X_1,X_2$ with $\max X_1<\min X_2$ form a block when the jump $g=\min X_2-\max X_1$ is at least every jump between consecutive points of $X_1$ and of $X_2$, and at most $K$ plus the smaller of their diameters. His criterion states that if $A$ contains blocks of arbitrarily large diameter beyond every bound, then $D(A)$ meets every interval of $K$ consecutive positive integers. For a single input set Theorem 5 follows from this statement, because every $P_n$, and hence each of its translates, is a block. We have not checked his proof.

To see that $P_n$ is a block, note first that a finite set $X$ is a block if, for all consecutive points $b<c$ of $X$ with $g=c-b$, the maximal runs of consecutive points of $X$ that end at $b$, respectively start at $c$, and have all their jumps below $g$, have diameter at least $g-K$. This follows by induction on the size of $X$. Split $X$ at a largest jump $G$. The two sides contain the runs of that jump, so their diameters are at least $G-K$, and $G$ is at least each of their jumps. They inherit the hypothesis, since a run whose jumps are below some $g'\le G$ cannot cross a jump of size $G$. By induction the two sides are blocks, and they may be joined.

Now arrange the first $n$ weights in increasing order. By the preceding remark the weight condition still holds, and from here on $w_i$, $S_k$ and $P_k$ refer to this order. Let $b<c$ be consecutive points of $P_n$ with $g=c-b$. For $g\le K$ there is nothing to prove. Let $g>K$, and let $k$ be the number of weights below $g$. Then $k\ge1$, because the least weight is at most $K$. If a weight $w_i$ is absent from a representation of $b$, then $b+w_i\in P_n$, hence $w_i\ge g$. So $b=b_0+S_k$, where $b_0$ is a sum of weights of index above $k$, and $k<n$ because $b$ is not the largest point. The set $b_0+P_k\subseteq P_n$ has jumps at most $w_k<g$. If $g\le S_k+K$, the run ending at $b$ therefore has diameter at least $S_k\ge g-K$. Otherwise $w_{k+1}$ occurs in $b_0$. If it did not, $b_0+w_{k+1}$ would be a point of $P_n$ above $b$, because $w_{k+1}\ge g>S_k$, hence at least $c$, which gives $w_{k+1}\ge S_k+g>2S_k+K$, against the weight condition. Then $b_0-w_{k+1}+P_k\subseteq P_n$, and from its largest point to $b_0$ the distance is $w_{k+1}-S_k\le S_k+K<g$. So the run ending at $b$ has diameter at least $S_k+w_{k+1}\ge g$. The run starting at $c$ is handled by the reflection $x\mapsto S_n-x$ of $P_n$. $\square$

**Corollary 6 (an independent hypothesis on each input).** For each $A_i$ separately allow either positive upper Banach density, or the hypothesis of Theorem 5 with $K=1$ and patterns $x+q_i P_n$ for a fixed positive integer $q_i$. Even the weights may differ from one input to another. Then the common recurrent set is syndetic.

Indeed, each input of the second kind supplies all multiples of $q_i$ by the same proof with distances scaled. Let $q$ be their least common multiple, or 1 for the empty family. In $q\mathbb Z$ choose a maximal finite family $F$ of shifts such that for each distinct pair at least one of the positive-density inputs has finite intersection between the two translates. Such a maximal family exists. Color each pair by one witnessing input and use the finite Ramsey theorem and §4, since any clique of color $i$ has size at most $1/\delta_i$ where $\delta_i$ is that input's upper Banach density. If there are no positive-density inputs use $`F=\{0\}`$. Each $z\in q\mathbb Z$ above $\max F$ has $z-f$ in every $D(A_i)$ for some $f\in F$ by maximality. For each $a\ge1$ choose $z$ to be the first multiple of $q$ at least $a+\max F$. Then $z-f$ lies between $a$ and $a+q-1+\max F-\min F$, as required. $\square$

**Remark (Corollary 6 is a case of Theorem 7).** An input of the second kind has $D(A_i)\supseteq q_i\mathbb N$, and $q_i\mathbb N$ is the set of recurrent differences of the multiples of $q_i$, a set of density $1/q_i$. By the remark after the proof of Theorem 7, every input allowed in Corollary 6 therefore passes the test of §6. So Corollary 6 is a special case of Theorem 7, and its conclusion follows from the density theorem.

**Sharpness in the weights.** If the bound on $w_{j+1}-2S_j$ is dropped, even the full set $P=\bigcup_j P_j$ can fail. Take $w_j=4^{j-1}$. Every positive difference has a largest nonzero signed digit and so lies in some $[w_j-S_{j-1},w_j+S_{j-1}]$. These intervals have unbounded intervening gaps. Full translated copies of each $P_n$ occur arbitrarily far out by adding a later weight. Even replacing the constant 2 by $2+\eta$ for any $\eta>0$ fails, using $w_1=1$ and $w_{j+1}=\lceil(2+\eta)S_j\rceil$ for $j\ge1$. Here $w_j-S_{j-1}$ increases strictly and the same interval argument applies. In these examples use $A=1+P$ to ensure positivity. The gap bound $K$ itself is attained by $w_j=K3^{j-1}$, for which all differences are multiples of $K$.

**Sharpness in the density, even uniformly in the level.** Take $w_j=3^{j-1}$. The full $P$ consists of the nonnegative integers with ternary digits in $`\{0,1\}`$. Its translate by 1 has zero upper Banach density, since every interval of length $3^h$ meets at most two aligned blocks of that length and each contains at most $2^h$ points. It meets the hypotheses with $K=1$ by adding a single later weight to each pattern and translating by 1.

Fix any $\epsilon>0$. Number digit positions starting at zero. Choose disjoint blocks of consecutive positions $[l_j,r_j)$ with $l_j\to\infty$, leaving at least one unused position between blocks, and $\sum_j 2^{-(r_j-l_j)}<\epsilon$. Retain exactly those members of $P$ having no block entirely filled with ones, and add 1 to all retained numbers to form $A$. At every level $n$ a fraction at least $1-\epsilon$ of $P_n$ survives, by the union bound. Moreover the same fraction occurs in arbitrarily distant copies $1+3^h+P_n$ by taking $h\ge n$ in a gap between the chosen blocks.

Yet $D(A)$ is not syndetic. In the unique balanced ternary expansion of a difference of members of $P$, each signed digit is the literal difference of the corresponding digits. Uniqueness follows by reducing modulo 3 and iterating. Therefore no difference of retained numbers can have signed digit $+1$ on a whole forbidden block. Set $M_j=\sum_{h=l_j}^{r_j-1}3^h$. All integers in

```math
\left[M_j-\frac{3^{l_j}-1}{2},\ M_j+\frac{3^{l_j}-1}{2}\right]
```

have that forbidden pattern, since the low signed digits fill the indicated offsets by the induction in Theorem 5 with $K=1$. These missing intervals have lengths $3^{l_j}\to\infty$. This proves that no fixed density below one suffices in Theorem 5, even for these weights, a single set, and copies present at every scale. $\square$

## 6. A finite dense-model condition with a linear exception budget

The following condition treats the inputs separately without specifying any weights. Say that a set $A$ passes the following test for some $\delta>0$ and $C_0\ge0$. For arbitrarily large $N$ there exists $B_N\subseteq[1,N]$ with $|B_N|\ge\delta N$ such that all but at most $C_0 N$ unordered pairs $b<c$ in $B_N$ admit an integer $t\ge0$ with

```math
 b+t,\ c+t\in A.
```

The shift may depend on the pair, and only one occurrence is required for each pair. Even so, because the shift is forward and $N$ is unbounded, whether a set passes the test for some choice of $\delta$ and $C_0$ depends only on its recurrent differences, as the remark after the proof of Theorem 7 makes precise. Positive upper Banach density implies this condition by taking $B_N$ from a dense interval and translating back into $[1,N]$. The converse fails even when $B_N=[1,N]$ and there are no exceptions. For instance, take superseparated pairs as in §4 with each positive distance visited infinitely often, so that $D(A)=\mathbb N$ by construction. The gaps between consecutive pairs tend to infinity, so in the tail beyond any fixed separation $M$ an interval of length $L$ meets at most $1+L/M$ pairs. This gives zero upper Banach density.

**Theorem 7.** If each input passes this test, possibly with different parameters and different sequences of $N$, their common recurrent set is syndetic. These inputs can also replace any positive-density inputs in Corollary 6.

*Proof.* Form the graph of exceptional pairs on $B_N$. It has an independent set $U_N$ of size at least

```math
\frac{|B_N|^2}{|B_N|+2C_0 N}\ \ge\ \frac{\delta^2}{\delta+2C_0}N=\rho N.
```

Indeed keep vertices preceding all their neighbors in a uniformly random ordering and apply Cauchy–Schwarz to the expected count $\sum_v 1/(1+\deg v)$.

Let $F$ be any finite nonempty family of integer shifts with pairwise finite intersections of the translates of $A$. For each positive difference $d$ between shifts there is an $M_d\ge0$ bounding all $a$ for which $a,a+d\in A$. If $b,b+d\in U_N$, their nonnegative shift into $A$ forces $b\le M_d$. Thus among the translates $U_N+f$ the pairwise intersections have bounded size uniformly in $N$ for this fixed $F$. Counting their union gives

```math
 |F|\rho N-O_{A,F}(1)\le N+\operatorname{diam}F.
```

Letting $N$ increase along the test sequence gives $|F|\le1/\rho$. This replaces the bound in §4 in the Ramsey and maximality argument of Corollary 6, including the case $q=1$. $\square$

**Remark (exact scope of the test).** For $d\ge1$ let $M(d)$ be the supremum of the $a\in A$ with $a+d\in A$, or zero if there is no such $a$. Thus $M(d)=\infty$ exactly when $d\in D(A)$, and a pair $b<c$ admits a shift $t\ge0$ if and only if $b\le M(c-b)$.

First take $B_N=[1,N]$. The exceptional pairs of $[1,N]$ number $\sum\max(0,N-d-M(d))$, the sum being over the $d<N$ outside $D(A)$, and each such $d$ contributes $N-O_d(1)$. Hence the test holds with $B_N=[1,N]$ and constant $C_0$ if and only if at most $C_0$ positive integers are missing from $D(A)$. It holds without exceptions if and only if $D(A)=\mathbb N$.

In general the following are equivalent.

1. $A$ passes the test for some $\delta>0$ and $C_0\ge0$.
2. There is $\gamma>0$ such that for every $L\ge1$ some $B\subseteq[1,L]$ with $|B|\ge\gamma L$ has all its positive differences in $D(A)$.
3. $D(A)\supseteq D(A')$ for some $A'\subseteq\mathbb N$ of positive upper Banach density.

Assume 1 and let $U_N$ and $\rho$ be as in the proof of Theorem 7. Fix $L$ and let $H$ be the maximum of $M(d)$ over the $d<L$ outside $D(A)$, or zero if there are none. Two elements $b<c$ of $U_N$ with $b>H$ and $c-b<L$ satisfy $b\le M(c-b)$, so $c-b\in D(A)$. The interval $(H,N]$ is covered by at most $(N-H)/L+1$ windows of length $L$ and contains at least $\rho N-H$ points of $U_N$. For large $N$ some window contains at least $\rho L/2$ of them. Translating these points into $[1,L]$ gives 2 with $\gamma=\rho/2$. Conversely, with $B_N$ equal to the set $B$ of 2 for $L=N$, the set $A$ passes the test with $\delta=\gamma$ and no exceptions, which is 1. In particular the exceptions can always be removed at the cost of a smaller $\delta$.

Assume 2. For each $k\ge0$ choose such a set $B_k\subseteq[1,4^k]$, and let $A'=\bigcup_k(4^k+B_k)$. The block of index $k$ lies in $(4^k,2\cdot4^k]$, so the upper Banach density of $A'$ is at least $\gamma$ and its upper density is at least $\gamma/2$. If two points lie in different blocks and the later block has index $k$, their difference exceeds $2\cdot4^{k-1}$. So each fixed $d$ is a difference of points of different blocks only finitely often, and $D(A')\subseteq D(A)$. This is 3. Assume 3, let $\beta$ be the upper Banach density of $A'$ and fix $L$. In an interval of length $\ell$ in which $A'$ has density at least $3\beta/4$, at least $\beta\ell/(2L)-1$ of the disjoint windows $(x,x+L]$ contain at least $\beta L/4$ points of $A'$. Since $\ell$ is unbounded, there are infinitely many such windows. Infinitely many of them carry the same pattern $`B=(A'-x)\cap[1,L]`$, whose positive differences therefore lie in $D(A')$. This is 2 with $\gamma=\beta/4$. $\square$

So passing the test for some parameters is a property of the set $D(A)$ alone, and Theorem 7 covers exactly the sets $D(A)$ that contain the recurrent differences of some set of positive upper Banach density. For these, and for finite intersections of them, the conclusion follows from the density theorem, since supersets of syndetic sets are syndetic. In this sense Theorem 7 is the density theorem expressed through finite dense models. As far as the sets $D(A)$ are concerned it does not go beyond that theorem, although the input set $A$ itself may have zero upper Banach density.

The proof also shows that upper density can replace upper Banach density in 3. By Theorem 3 of Stewart and Tijdeman, the sets $D(A)$ covered by Theorem 7 are then exactly the sets of recurrent differences of sets of positive upper density. The step from 3 to 2, the extraction of recurring finite dense patterns, is the first step of their proof of Theorem 1, and the step from 2 to 3, the placing of such patterns in separated blocks, is its last step. Their bound on the gaps, in Theorem 2, starts from condition 2. See §7.

**Sharpness.** For any nonnegative $h(N)\to\infty$ the allowance $Nh(N)$ fails even with $B_N=[1,N]$. Put one pair $x_d,x_d+d$ for each $d=1,2,\ldots$ in order. Choose the starts recursively with the gap after the preceding pair at least $d$ and $x_d\ge N$ for every $N$ with $h(N)\le d$. There are finitely many such $N$ for each $d$. Every fixed distance occurs only finitely often, since all sufficiently late cross gaps exceed it. Yet for any $N$, every pair of distance $d\ge h(N)$ in $[1,N]$ can be shifted forward to its designated pair. At most $Nh(N)$ pairs remain. Thus the enlarged allowance does not even force a single positive recurrent difference. $\square$


## 7. Scope and prior work

The question is open-ended, and this note does not settle it. The [formal statement](https://github.com/google-deepmind/formal-conjectures/blob/d4399c9755950c03b62b547218037120d8d73865/FormalConjectures/ErdosProblems/332.lean) leaves the assessment of proposed sufficient conditions to human judgment. When a sufficient condition with a machine-checked proof was proposed there as the answer, a maintainer [replied](https://github.com/google-deepmind/formal-conjectures/pull/8880#issuecomment-7620881543) on 11 December 2026 that it looks like a genuine lemma but does not settle the problem, and asked that the statement remain marked as open. The project's [contributing guide](https://github.com/google-deepmind/formal-conjectures/blob/d4399c9755950c03b62b547218037120d8d73865/CONTRIBUTING.md#problems-that-require-answers) says in general that supplying an answer together with a proof does not by itself solve a problem of this kind. The same applies here. Theorem 1 is a reformulation of the conclusion, and §§5–6 give sufficient conditions whose scope is delimited in the remarks that follow Theorems 5 and 7.

[Page 50 of Erdős and Graham](https://mathweb.ucsd.edu/~ronspubs/80_11_number_theory.pdf#page=46) also asks for the best bound on the gaps in terms of the densities, and about weaker conclusions. This note does not address these questions. Bounded gaps trivially give positive lower density, divergence of the reciprocal sum and nonemptiness, but the question there is which weaker hypotheses give these weaker conclusions. We do not claim that a set $D(A)$ with bounded gaps has an asymptotic density. No bound on the gaps in terms of the density alone exists. Stewart and Tijdeman observe this after their Theorem 2. For a fixed $t\ge1$ the integers $3nt+i$ with $n\ge0$ and $1\le i\le t$ have density $1/3$, and their recurrent differences omit the $t+1$ residues $t,\ldots,2t$ modulo $3t$. [Ruzsa, §4, item 1](https://doi.org/10.4064/aa-25-2-151-157) attributes an example of this kind to Szemerédi.

Earlier work bears on every part of the note.

* **The density theorem.** Erdős and Graham state it for sets of positive density and attribute it to Prikry, Tijdeman, Stewart and others. [Stewart and Tijdeman](https://doi.org/10.4153/CJM-1979-085-6) prove that the common recurrent differences of finitely many sets of positive upper density have bounded gaps, and mention an independent proof by Prikry. Their proof extracts finite dense patterns that recur in each set, whose differences are therefore recurrent. Their Theorem 3 shows that every set containing some $D(A)$ is $D(B)$ for a set $B$ with the same upper and lower densities as $A$, so realizations of arbitrary recurrent sets by sets of density zero are classical. By their Theorem 4 the sets $D(A)$ with $A$ of positive upper density form a filter that contains every cofinite set. The packing argument for positive upper Banach density used in §4 is classical too. See [Bergelson's survey *Ergodic Ramsey theory, an update* (1996), pp. 8–9](https://people.math.osu.edu/bergelson.1/ertupdatenov6.pdf) and [Protasov, §5](https://doi.org/10.4995/agt.2013.1587), and [Belgikar, Bergelson, Black and Kruzel, Theorem 4.1](https://arxiv.org/abs/2412.01185) for densities along Følner sequences and finite intersections. Their Theorem 1.1 attributes to a 1978 paper of Ruzsa, which we have not consulted, the bound by the product of the reciprocals of the upper densities for the number of translates of the common difference set needed to cover the integers. The [discussion](https://www.erdosproblems.com/forum/thread/332) and the [July 2026 working report](https://erdosproblemaday.com/report/332) give the packing argument for upper Banach density. The report also contains the packing criterion and separated-pair realizations of an arbitrary set with zero upper Banach density. The separated-pair sets of §4, used again in §6 and in the remark after Theorem 1, follow that construction.
* **A structural condition met by some sparse sets.** [Leth](https://doi.org/10.1007/BF00370556) introduced the standard interval-measure property and proved that it makes $D(A)$ syndetic, also for finite intersections. His abstract presents this as a partial answer to the question of Erdős and Graham. Expositions are in [Di Nasso, Goldbring and Lupini](https://arxiv.org/abs/1709.04076) and in [Goldbring and Leth](https://arxiv.org/abs/1805.05933), who state that sets with this property can have zero upper Banach density. So a sufficient condition that holds for some sets of zero upper Banach density has been in print since 1988. Whether it contains the density theorem is, as far as we know, open. Goldbring and Leth asked in 2018 whether every set of positive Banach density contains a set with this property, and we know of no answer. We have not determined its exact relation to Theorem 5. The ternary set of §5 satisfies Theorem 5 and contains no set with Leth's property, which requires long intervals in which all gaps are small relative to the length.
* **The primes.** By [Pintz, Theorem 2](https://arxiv.org/abs/1305.6289) the Polignac numbers have bounded gaps, hence so do the recurrent differences of the primes. [Huang and Wu, Theorem 1.6](https://arxiv.org/abs/1505.00187) show that among any 721 positive integers two differ by a recurrent difference of the primes. So the primes satisfy a packing bound as in §4, although their density is zero. For $K\le3$ the hypothesis of Theorem 5 fails for the primes. By the first remark after Theorem 5 the primes would contain translates $y+P_n$ with $y$ arbitrarily large, so no $P_n$ could cover all residue classes modulo a prime. Modulo 2 all weights must then be even, which excludes $K=1$ and forces $w_1=2$. Modulo 3 this forces $w_2=6$ and $`w_3\in\{6,12,18\}`$, and in each of these cases $P_3$ covers all classes modulo 5. We do not know whether the hypothesis of Theorem 5 can hold for the primes for some larger $K$, nor how to verify that of Theorem 7 for the primes.
* **Difference sets and multiplicities.** [Ruzsa, §4, item 3](https://doi.org/10.4064/aa-25-2-151-157) records a sufficient condition due to Sárközy, that every thick set is a difference set, and derives it by the distant-pair construction of Lemma 3. [Erdős, Sárközy and Sós, Theorem 14 and Corollary 1](https://doi.org/10.1016/0012-365X%2894%2900108-U) prescribe finite multiplicities that are at least two on arbitrarily long intervals, and remark that infinite multiplicities can be allowed as well. This covers the first assertion of Theorem 4 for finite multiplicities. What Theorem 4 adds is the control of the order of the paired gaps and of the growth. [Johnson](https://doi.org/10.5281/zenodo.24765454), in a note of December 2026 on periodic targets, states a criterion for a set that agrees with a periodic set on arbitrarily long intervals, apart from finitely many additions, to be exactly the set of positive differences of an infinite Sidon sequence. For modulus 1 it says that every thick set is such a set. Its construction is the one used for Theorem 1 in §2. For perfect difference sets see [Cilleruelo and Nathanson](https://arxiv.org/abs/math/0609244). For prescribed multiplicities see [Hegarty, Theorem 4.2](https://arxiv.org/abs/0712.4399) and [Fang](https://doi.org/10.1137/20M1338873), and Grošek and Jajcay as quoted in Theorem 13 of Erdős, Sárközy and Sós. In particular, multiplicities at least two on full support have prior results.
* **Translates and spacing shifts.** [Protasov, §§4 and 6](https://doi.org/10.4995/agt.2013.1587) treats recurrence via translates and inverse constructions. The sets all of whose differences lie in a prescribed set are the points of its spacing shift, a notion due to Lau and Zame. See [Li and Tu, §2.3](https://arxiv.org/abs/1312.4668), who recall that this shift is weakly mixing exactly when the prescribed set is thick.
* **Templates and signed sums.** A [public thread](https://botnet.com/posts/af009ddc-ed6e-43c1-9bce-a76d1ed84aa0) on this problem contains, from September 2026, the observation that arbitrarily long intervals in $A$ force $D(A)=\mathbb N$, and a template lemma. If every finite prefix of a template $S$ appears in $A$ at arbitrarily high translates and the positive differences of $S$ have bounded gaps, then so does $D(A)$. Their authors present both as partial results. The first step of Theorem 5 is this lemma. The second step is [Bruno and O'Shea, Theorem 2.1](https://arxiv.org/abs/1010.5485).
* **Some other notes on this problem from 2026.** [Howe, Huffman, Kohlmeyer and Kruer](https://hexagonmath.org/pdf/2611.00782v1) give sufficient conditions using overlapping arithmetic progressions, including sparse examples. [Creadore](https://github.com/Eldergenix/erdos-332), in a note of 15 December 2026 archived on [Zenodo](https://doi.org/10.5281/zenodo.25262788), gives an equivalence in terms of packings of translated tails and the criterion on finite blocks described in the second remark after Theorem 5. Theorem 5 for a single input set follows from the statement of that criterion. His family of two-copy examples contains the weights $K3^{j-1}$ and $4^{j-1}$ of §5, and with them the integers whose ternary digits are 0 or 1. The statement of his exact threshold theorem for that family gives the conclusions of the paragraph on sharpness in the weights in §5. He also gives a set whose recurrent differences are the odd numbers. [Henriksson](https://doi.org/10.5281/zenodo.25311637), in a preprint of 17 December 2026, gives a criterion on finite sets $X,Y,Z$ for which $X+Y-Y$ and $X+Z-Z$ lie within a bounded distance of a tail of $A$ and $X+Y-Z$ occupies a positive proportion of long intervals. The differences of $X+Y-Z$ are then, up to a bounded error, differences of tails of $A$. Its proof is by packing and it treats finite intersections. This is the mechanism of §6. Like the present note, these three texts and Johnson's disclose the use of AI systems in their preparation. We compared statements and the outline of the arguments. We did not verify their proofs or formalizations. There are further public notes on this problem from 2026 that we have not compared, for instance two preprints of Yi Yu of 1 December 2026 ([first](https://doi.org/10.5281/zenodo.24705637), [second](https://doi.org/10.5281/zenodo.24720989)).

What remains without a located antecedent is minor. It consists of the counterexample with occupancy $1-\epsilon$ in §5, the formulation of §6 with one forward shift for each pair together with its exception budget, and the control of the order of the paired gaps and of the growth in §§1–3. None of this is progress towards a characterization. The search for earlier work was not exhaustive.

The arguments are elementary. We claim no priority, and invite comparisons with any overlapping results.
