---
title: "The Cost of Certifying Ensemble Reliability under Dependent Failures"
subtitle: "Partial identification of common-failure risk, and what a low-order error report can certify"
author:
  - "Xiaoan Liu^1^, Yuemin Xu^1^ ^\\*^"
date: "2026-12-08"
lang: en-US
---

<div class="authornote">

^1^ School of Basic Medical Sciences, Gansu Medical College, Pingliang, Gansu, China

^\\*^ Correspondence: Yuemin Xu, jizhuwodeshe@163.com

ORCID: Xiaoan Liu 0009-0009-2516-7476; Yuemin Xu 0009-0000-3779-1772

</div>

## Abstract

Ensembles are often justified by marginal accuracy or by the observation that two models fail on different cases. Neither statement identifies the risk that every member fails on the same case. We treat this common-failure risk as a partial-identification object and ask what low-order error statistics can certify. The sharp bounds are two linear programs over the joint error atoms; we give closed forms for marginal-only observations and for three models with pairwise statistics. We prove that observing every proper marginal still leaves a non-trivial interval for the all-fail event, and that at order $K-1$ only the top event has positive value of information. Under an exchangeable latent-failure model, the target becomes a truncated moment problem: one moment leaves the gap $q^K\le P_K\le q$, and two moments, when the latent second moment is known or identified by repeated labels, admit a sharp interval with an explicit Hermite-majorant proof. We then separate two deployment targets. A floor certificate needs one moment once a support gap is assumed. Exact model selection is maximally expensive: every candidate marginal is necessary, even for adaptive policies, and a permutation symmetry reduces the count to the number of orbits. A total-variation shift moves each source endpoint by at most $\delta$ (so the interval width grows by at most $2\delta$) and makes the source-upper-bound rule $2\delta$-optimal. The results give a cost ladder from one moment to all candidate marginals, and they mark what remains open: finite-sample coverage, approximate selection under restricted classes, higher-moment tail geometry, and shift estimation.

**Keywords:** ensemble reliability; dependent failures; partial identification; tail geometry; selection; adaptive certification; distribution shift.


## 1. Introduction

A hospital rarely deploys one model. It may run a pathology model and a second model trained on a different encoder, and it may route a case from one to the other when the first is unsure. The usual evidence for such a design is a marginal accuracy, an average correlation, or a diversity score. These numbers answer a low-order question. The safety question is higher-order: what is the probability that both models fail on the same case, and can a deployment rule be certified from the statistics that are available before deployment?

This paper is about the identification gap between those two questions. The gap is not a small-sample problem. Even with infinite data, the low-order error statistics may be compatible with several joint laws that give different all-fail risks and different optimal model subsets. A point estimate from a validation set is an estimate of one joint law. It is not a certificate for the class of laws that agree with the observed statistics.

We study five objects.

1. **The sharp interval.** For a fixed family of observed marginals, the set of compatible all-fail probabilities is the projection of a polytope. Its endpoints are two linear programs (LPs). This is the basic identification result.

2. **Low-order insufficiency.** Observing every marginal of order at most $K-1$ still does not identify the all-fail event. An alternating signed measure preserves all proper marginals and moves the top atom. The gap can be quantified, and at order $K-1$ it is exactly the smallest positive and negative atoms.

3. **Tail geometry.** Under an exchangeable latent-failure model, the target is a moment $\mathbb E[Q^K]$. One moment gives the gap $q^K\le \mathbb E[Q^K]\le q$; the same marginal is compatible with a floor tail and with a bounded tail. Two moments give a sharp interval, with a Hermite-majorant proof. A support bound and a tail-mass cap have explicit three-point extremal laws.

4. **The cost of selection.** The floor target and the selection target have different information prices. A floor certificate is a maximum of one-moment bounds, so one moment suffices and the cost-effective choice is a ranking problem. Exact selection needs every candidate marginal: with $C$ candidates (the number of (r+1)-subsets), no proper subfamily suffices, even adaptively. A permutation symmetry reduces the count to the number of orbits.

5. **Distribution shift.** If the target law is within total variation $\delta$ of the source, each source endpoint moves by at most $\delta$ (interval width by at most $2\delta$), and the source-upper-bound rule is $2\delta$-optimal in the target. This is a Lipschitz certificate, not a sharp shift theory.

The through-line is a cost ladder. Structure buys observations. The floor target is cheap because a floor is a one-dimensional maximum. Selection is expensive because it needs the relative ordering of all candidates. Exchangeability is cheap because it collapses the candidates to one orbit. A shift is a tax proportional to the distance between source and target. The ladder is the paper's practical message: before asking for a better ensemble, ask which object is being certified and what information that object requires.

### Relation to earlier work

The interval logic is the partial-identification logic of Fréchet and Hoeffding, developed by Manski as the object of inference rather than a nuisance. Truncated moment bounds are classical; the two-moment interval here is an explicit Hermite certificate for the tail of a bounded latent variable. The ensemble literature has studied diversity, bagging, and mixture-of-experts routing, but usually under a specified joint law or with a held-out estimate of one law. Our question is prior to that step: is the gain or the risk identified by the statistics that a deployer can actually see?

What the paper characterises is the information content of low-order error data: which certification targets they close, at what width, and what observing one more order costs.


## 2. Setting and notation

There are $K$ classifiers. For a case, let

$$
E_i=\{\text{classifier }i\text{ is wrong}\},\qquad i=1,\dots,K.
$$

For a nonempty $S\subseteq[K]$, write

$$
p_S=P\left(\bigcap_{i\in S}E_i\right),\qquad p_\emptyset=1.
$$

The all-fail probability is $p_{[K]}$. The order-$r$ observation is

$$
O_r=\{p_S:\ 1\le |S|\le r\}.
$$

In an audit, $r=1$ is the marginal error rates, $r=2$ adds pairwise common errors, and so on. The $p_S$ are population quantities. Sampling error is a separate layer and is not covered by the identification results.

The atom variable for $T\subseteq[K]$ is

$$
a_T=P\left(\bigcap_{i\in T}E_i\ \cap\ \bigcap_{i\notin T}E_i^{c}\right).
$$

Then $a_T\ge0$, $\sum_T a_T=1$, and $p_S=\sum_{T\supseteq S}a_T$. The vector $a$ is a probability law on the $2^K$ failure patterns.

Two targets recur.

- **All-fail risk:** $p_{[K]}=a_{[K]}$.
- **Selection:** for a family of candidate subsets of size $r+1$, choose the subset with the smallest risk $p_S$.

The first target is a single coordinate. The second is an argmin over $C$ coordinates, where $C$ is the number of (r+1)-subsets. The difference in information cost between them is the main theme.


## 3. The sharp interval is a linear program

**Theorem 1 (sharp linear program (LP) characterization).** For fixed $r$, the set of all $p_{[K]}$ compatible with $O_r$ is the projection of

$$
\mathcal P_r=\left\{a\ge0:\ \sum_T a_T=1,\ \sum_{T\supseteq S}a_T=p_S\ \text{for all }1\le|S|\le r\right\}
$$

onto the coordinate $p_{[K]}=a_{[K]}$. Its sharp bounds are

$$
\underline p_{[K]}(O_r)=\min_{a\in\mathcal P_r}a_{[K]},\qquad
\overline p_{[K]}(O_r)=\max_{a\in\mathcal P_r}a_{[K]}.
$$

Both bounds are attained, and no smaller interval contains every compatible law.

*Proof.* $\mathcal P_r$ is a compact polytope and the objective is linear, so the extrema are attained at vertices. Every $a\in\mathcal P_r$ defines a joint law with the observed marginals, and every compatible law gives such an $a$. The image is therefore exactly the interval between the two extrema. $\square$

The LP has $2^K$ variables. For small $K$ it is exact and fast. For large $K$ it is a compact representation of the identification problem, not a deployment algorithm.

### 3.1 Marginal-only observations

**Proposition 2.** With $q_i=p_{\{i\}}$,

$$
\max\left(0,\ \sum_{i=1}^{K}q_i-(K-1)\right)
\ \le\ p_{[K]}\ \le\
\min_{1\le i\le K}q_i.
$$

Both bounds are sharp.

The upper bound is $p_{[K]}\le q_i$. The lower bound is the union bound $P(\cup_iE_i)\le\sum_iq_i$, hence $p_{[K]}\ge1-\sum_iq_i$, together with $p_{[K]}\ge0$. Nested events attain the upper bound; a minimal-overlap construction attains the lower bound.

### 3.2 Three models, pairwise statistics

For $K=3$ and $r=2$, write $q_i=p_{\{i\}}$, $q_{ij}=p_{\{i,j\}}$, and $x=p_{123}$. The atom nonnegativity constraints give

$$
\max\left(0,\ q_{12}+q_{13}-q_1,\ q_{12}+q_{23}-q_2,\ q_{13}+q_{23}-q_3\right)
\ \le\ x\ \le\
\min\left(q_{12},q_{13},q_{23},\ 1-\sum_iq_i+\sum_{i<j}q_{ij}\right).
$$

The interval is sharp. Its width can be positive: all pairwise common-failure rates can be known while the triple-failure rate is not.


## 4. Low-order insufficiency

The previous section shows that pairwise statistics can leave the triple risk unidentified. The stronger statement is that even order $K-1$ is insufficient.

**Theorem 4 (order-$(K-1)$ insufficiency).** For every $K\ge2$, the observed vector $O_{K-1}$ does not determine $p_{[K]}$.

*Proof.* Define the signed measure

$$
z_S=(-1)^{K-|S|},\qquad S\subseteq[K].
$$

For every proper $S\subsetneq[K]$,

$$
\sum_{T\supseteq S}z_T
=\sum_{j=0}^{K-|S|}(-1)^{K-|S|-j}\binom{K-|S|}{j}
=(1-1)^{K-|S|}=0.
$$

The full-set coordinate is $z_{[K]}=1$. Take a joint law $a$ with full support and add $\varepsilon z$. All marginals of order at most $K-1$ are unchanged, while $a_{[K]}$ becomes $a_{[K]}+\varepsilon$. For small $\varepsilon>0$, $a+\varepsilon z$ is a probability law. Two laws agree on $O_{K-1}$ and disagree on the top event. $\square$

For $K=4$, the alternating vector is $+1$ on the full set, $-1$ on triples, $+1$ on pairs, $-1$ on singletons, and $+1$ on the empty set. Starting from the uniform atom law $1/16$ and taking $\varepsilon=0.01$ changes the top atom from $0.0625$ to $0.0725$ while every proper marginal is unchanged. The witness is a population construction; the numerical check is Appendix B.

**Corollary 4.1 (selection is not certifiable from low-order statistics).** If a selector uses only $O_r$ with $r\le K-1$ and its decision depends on $p_{[K]}$, then there are two worlds with the same observations and different optimal decisions. No such selector is certifiable without an interval, a worst-case guarantee, or an additional assumption.

### 4.1 Quantitative lower bounds

Theorem 4 proves a positive gap but does not quantify it. The next result does.

**Theorem 5 (alternating-atom lower bound).** Let $a$ be any compatible atom vector, and set

$$
A_+=\min_{T:z_T=+1}a_T,\qquad A_-=\min_{T:z_T=-1}a_T,
$$

with $z_T=(-1)^{K-|T|}$. For every $1\le r\le K-1$, the sharp interval for $p_{[K]}$ has width at least $A_++A_-$. Equivalently, it contains $[a_{[K]}-A_+,\ a_{[K]}+A_-]$.

*Proof.* For any $S$ with $|S|\le K-1$, the alternating sum over supersets is zero. Hence $a(t)=a+tz$ has the same marginals of order at most $K-1$ for every $t$. It is nonnegative exactly on $t\in[-A_+,A_-]$, and $p_{[K]}(a(t))=a_{[K]}+t$. The segment is feasible. $\square$

**Theorem 6 (subcube alternating bound).** Fix $1\le r\le K-1$ and $U\subseteq[K]$ with $|U|=r+1$. Define

$$
z^U_T=
\begin{cases}
(-1)^{r+1-|T|},&T\subseteq U,\\
0,&T\nsubseteq U,
\end{cases}
$$

and $A_+^U=\min_{T\subseteq U:z^U_T=+1}a_T$, $A_-^U=\min_{T\subseteq U:z^U_T=-1}a_T$. Then the sharp interval has width at least $A_+^U+A_-^U$, and therefore

$$
\operatorname{width}(\mathcal I_r)\ge B_r:=\max_{|U|=r+1}\left(A_+^U+A_-^U\right).
$$

*Proof.* The localized alternating vector preserves all marginals of order at most $r$, is feasible on a segment, and moves the top atom by the same $t$. $\square$

The bound is computable from the atom vector and decreases with $r$. It is the best local alternating gap over all $(r+1)$-model blocks. The gap is governed by the smallest atoms in the block, not by a global correlation.

### 4.2 Sharpness at order $K-1$

**Theorem 7 (sharpness at order $K-1$).** If the observation is the full set of proper marginals, then

$$
\mathcal I_{K-1}
=\left[p_{[K]}-A_+,\ p_{[K]}+A_-\right],
$$

and its width is exactly $A_++A_-$.

*Proof.* The map from the $2^K$ atoms to the $2^K-1$ proper marginals has rank $2^K-1$. The full marginal transform is invertible, and omitting the top marginal leaves one null direction, spanned by $z_T=(-1)^{K-|T|}$. The feasible set is the intersection of the affine line $a+tz$ with the nonnegative orthant, which is exactly $t\in[-A_+,A_-]$. $\square$

**Corollary 7.1 (only the top event is informative).** At order $K-1$, every event of order at most $K-1$ is a function of the observed marginals and has zero value of information. The only single event that shrinks the interval is the top event. Observing it collapses the interval to a point, and its value of information is $A_++A_-$.

The decision consequence is direct. If the interval crosses a threshold, no rule based on proper marginals can certify deploy or reject. The audit must observe the top event or impose a structural assumption that removes one side of the alternating direction.


## 5. Exchangeable tail geometry

A common structural assumption is exchangeability: the models are conditionally i.i.d. given a latent failure propensity $Q\in[0,1]$,

$$
P(E_i=1\mid Q)=Q,\qquad E_1,\dots,E_K\ \text{independent given }Q.
$$

Then for $|S|=j$,

$$
p_S=\mathbb E[Q^j]=:m_j,
$$

so the order-$r$ statistics are the first $r$ moments of $Q$, and the target is $P_K=\mathbb E[Q^K]$. This is a truncated moment problem on $[0,1]$.

**Proposition 8.1 (the latent second moment is not identified by binary labels).** Suppose each case carries one binary label $Y\in\{0,1\}$ with $P(Y=1\mid Q)=Q$. The law of $Y$ depends on $Q$ only through $q=\mathbb E Q$. For every $s\in[q^2,q]$ there is a distribution of $Q$ with $\mathbb E Q=q$ and $\mathbb E[Q^2]=s$ that produces the same binary marginal. Hence $q$ is identified and $s$ is not.

*Proof.* The observed marginal is $P(Y=1)=\mathbb E[P(Y=1\mid Q)]=\mathbb E Q=q$, so every $Q$ with mean $q$ gives the same binary law. For $q<1$ and $s\in[q^2,q]$, put $\lambda=(s-q^2)/(q-q^2)\in[0,1]$ and let $Q$ equal $q$ with probability $1-\lambda$ and equal a Bernoulli$(q)$ draw with probability $\lambda$. Then $\mathbb E Q=q$ and $\mathbb E[Q^2]=(1-\lambda)q^2+\lambda q=s$. At the endpoints, $Q\equiv q$ gives $q^2$ and the Bernoulli law gives $q$. The bounds themselves are Cauchy–Schwarz and $Q\le1$. $\square$

**Remark 8.2 (one label per case is essential).** With repeated binary labels per case, the distribution of $Q$ can be identified nonparametrically, and then $s$ is estimable. The present data have one label per case. The two-moment interval is therefore a **structural sensitivity** statement: it says what a known second moment would buy, not what the labels alone can buy. Collecting more labels estimates $q$ more precisely but does not identify $s$.

**Corollary 8.3 (two labels per case identify the second moment).** Suppose each case carries two independent binary labels $Y_1,Y_2\in\{0,1\}$ with $P(Y_j=1\mid Q)=Q$. Then
$$
s=\mathbb E[Q^2]=P(Y_1=1,Y_2=1).
$$
With $n$ duplicated cases, the double-failure count is Binomial$(n,s)$, and Hoeffding gives
$$
P\left(|\hat s-s|\ge\sqrt{\frac{\log(2/\alpha)}{2n}}\right)\le\alpha.
$$
Thus $s$ is identifiable at the cost of two labels per case. The one-label data in this paper do not pay that cost.

*Proof.* Conditional independence gives $P(Y_1=1,Y_2=1\mid Q)=Q^2$; take expectations. The Hoeffding bound is the standard Bernoulli bound. $\square$

**Theorem 8 (one-moment gap).** Under exchangeability, given $q=m_1$, for every $K\ge1$,

$$
q^K\le P_K\le q.
$$

Both endpoints are sharp: $Q\equiv q$ gives $q^K$, and $Q\in\{0,1\}$ with $P(Q=1)=q$ gives $q$.

*Proof.* $Q^K\le Q$ gives the upper bound. Jensen gives the lower bound. $\square$

The certification gap is $q-q^K$. For small $q$ it is of order $q$; for $q$ near $1$ it is of order $K(1-q)$. The upper endpoint is a floor/atom-at-one tail; the lower endpoint is a homogeneous tail. The same marginal can hide either.

**Theorem 9 (tail-class non-identifiability).** Fix $q\in(0,1)$ and $K\ge2$. For every $t\in[q^K,q)$, there are two exchangeable laws with $\mathbb E Q=q$ and $\mathbb E[Q^K]=t$: one with an atom at $1$, one with $\operatorname{ess\,sup}Q<1$. Hence the marginal identifies neither $P_K$ nor the tail class.

*Proof.* For the floor law, take $Q\in\{x,1\}$ with $P(Q=1)=p$; eliminating $x$ gives a continuous $t(p)$ whose image covers the interval. For the bounded law, take $Q\in\{0,\rho\}$ with $P(Q=\rho)=q/\rho$; then $P_K=q\rho^{K-1}$, which covers $[q^K,q)$ as $\rho\in[q,1)$. $\square$

### 5.1 Two moments are sharp

The second moment shrinks the interval. The sharp two-moment result is the following.

**Theorem 10 (sharp two-moment interval).** Let $0<q<1$ and $q^2\le s\le q$. Put

$$
a=\frac{q-s}{1-q},\qquad
w=\frac{s-q^2}{1-2q+s}.
$$

For every $K\ge2$,

$$
\frac{s^{K-1}}{q^{K-2}}
\ \le\ \mathbb E[Q^K]\ \le\
w+(1-w)a^K
$$

for every $Q\in[0,1]$ with $\mathbb E Q=q$ and $\mathbb E[Q^2]=s$. Both endpoints are sharp.

*Proof.* The lower bound is Lyapunov. For the upper bound, let $g$ be the quadratic with $g(a)=a^K$, $g^{\prime}(a)=Ka^{K-1}$, $g(1)=1$. The Hermite error at the double node $a$ and the simple node $1$ is

$$
x^K-g(x)=\frac{K(K-1)(K-2)}{6}\xi_x^{K-3}(x-a)^2(x-1)\le0
$$

on $[0,1]$ for $K\ge3$; for $K=2$, $g=x^2$. Thus $x^K\le g(x)$. The two-point law with mass $w$ at $1$ and $1-w$ at $a$ has the required moments and attains equality. $\square$

For $q=0.2$, $s=0.08$, $K=10$, the lower law puts mass $0.5$ at $0$ and $0.5$ at $0.4$, giving $0.000052428800$; the upper law puts mass $0.941176471$ at $0.15$ and $0.058823529$ at $1$, giving $0.058823534839$. A 20001-point LP gives $[0.000052428859,\ 0.058823534839]$. The construction is analytic; the numerical comparison is in Appendix B.

**Corollary 10.1 (bounded support).** Let $0<q<u\le1$, $q^2\le s\le qu$, and $Q\in[0,u]$. Put

$$
a=\frac{s-qu}{q-u},\qquad m=\frac{q-a}{u-a}.
$$

Then

$$
\frac{s^{K-1}}{q^{K-2}}
\ \le\ \mathbb E[Q^K]\ \le\
m u^K+(1-m)a^K,
$$

and both endpoints are sharp.

*Proof.* The lower bound is Lyapunov; the equality law has mass $q^2/s$ at $s/q$ and the rest at zero. The upper bound uses the Hermite quadratic at the double node $a$ and the simple node $u$; the error has the sign $(x-a)^2(x-u)\le0$ on $[0,u]$. $\square$

**Corollary 10.2 (value of the second moment).** The two-moment interval of Theorem 10 is contained in the one-moment interval \([q^K,q]\). Its width reduction is at most \(q-q^K\), and this bound is attained at \(s=q^2\) (the law \(Q=q\)) and at \(s=q\) (the Bernoulli law). Hence the largest possible value of the second moment is

$$
\max_{0<q<1}\left(q-q^K\right)
= q^{*}-q^{* K},
\qquad
q^{*}=K^{-1/(K-1)}.
$$

For \(K=2\), \(q^{*}=0.5\) and the value is \(0.25\); for \(K=10\), \(q^{*}=0.7742636826811271\) and the value is \(0.6968373144130143\); for \(K=50\), \(q^{*}=0.9232666380908421\) and the value is \(0.9048013053290251\). As \(K\) grows, \(q^{*}\to1\): rare failures never maximize the value of the second moment.

*Proof.* Containment is immediate because the observed moments are the same. The one-moment interval has width \(q-q^K\). Differentiating \(q-q^K\) gives \(1-Kq^{K-1}=0\), hence \(q^{*}=K^{-1/(K-1)}\); the second derivative is \(-K(K-1)q^{K-2}<0\), so this is the maximum. At \(s=q^2\) the law is degenerate at \(q\); at \(s=q\) it is Bernoulli. $\square$

**Lemma 10.2.1 (monotonicity of the two-moment endpoints).** Fix \(q\) and put \(x=(q-s)/(1-q)\in[0,q]\). The upper endpoint is
$$
U(s)=F(x)=\frac{q-x+(1-q)x^K}{1-x},
\qquad
F^{\prime}(x)=\frac{(1-q)\left[-1+Kx^{K-1}(1-x)+x^K\right]}{(1-x)^2}\le0,
$$
because \(Kx^{K-1}(1-x)+x^K\) is the probability of at least \(K-1\) failures in \(K\) Bernoulli\((x)\) trials. Hence \(U(s)\) is nondecreasing in \(s\). The lower endpoint \(L(s)=s^{K-1}/q^{K-2}\) is increasing. Therefore, for \(s_{\mathrm lo}\le s_{\mathrm hi}\),
$$
\left[L(s_{\mathrm lo}),\ U(s_{\mathrm hi})\right]
$$
contains every \(P_K\) compatible with any \(s\in[s_{\mathrm lo},s_{\mathrm hi}]\).

*Proof.* The derivative computation is above; the binomial probability is at most one, so \(F^{\prime}\le0\). Since \(x\) decreases as \(s\) increases, \(U\) increases. The lower endpoint is a positive power of \(s\). $\square$

**Corollary 10.3 (finite-sample outer band from duplicated labels).** Suppose \(q\) is known and \(n\) cases carry two independent labels each. Let \(\hat s\) be the double-failure rate and
$$
\varepsilon_s=\sqrt{\frac{\log(2/\alpha)}{2n}},
\qquad
s_{\mathrm lo}=\max(q^2,\hat s-\varepsilon_s),
\qquad
s_{\mathrm hi}=\min(q,\hat s+\varepsilon_s).
$$
With probability at least \(1-\alpha\),
$$
P_K\in\left[L(s_{\mathrm lo}),\ U(s_{\mathrm hi})\right].
$$

*Proof.* Corollary 8.3 gives \(P(|\hat s-s|\ge\varepsilon_s)\le\alpha\); on the complement, \(s\in[s_{\mathrm lo},s_{\mathrm hi}]\), and Lemma 10.2.1 applies. $\square$

**Remark 10.3.1.** The band is conservative: it evaluates the endpoints at the worst corners of the \(s\)-interval, so it is wider than the known-\(s\) interval. It also assumes \(q\) is known. If \(q\) is estimated, the outer problem is two-dimensional and the endpoint monotonicity in \(q\) must be checked separately.

**Corollary 10.4 (joint \(q,s\) box from duplicated labels).** Suppose \(n\) cases carry two independent labels each, and let \([q_{\mathrm lo},q_{\mathrm hi}]\) and \([s_{\mathrm lo},s_{\mathrm hi}]\) be simultaneous confidence intervals at level \(1-\alpha\). Then
$$
P_K\in\left[\max\left(q_{\mathrm lo}^K,\ L(s_{\mathrm lo},q_{\mathrm hi})\right),\ \min(q_{\mathrm hi},s_{\mathrm hi})\right].
$$
*Proof.* The lower bound \(q_{\mathrm lo}^K\) follows from \(P_K\ge q^K\). The bound \(L(s_{\mathrm lo},q_{\mathrm hi})\) follows because \(L(s,q)=s^{K-1}/q^{K-2}\) is increasing in \(s\) and decreasing in \(q\). The upper bound follows from \(P_K\le\min(q,s)\le\min(q_{\mathrm hi},s_{\mathrm hi})\). $\square$

The upper bound is not merely valid; it is the sharp upper endpoint of the box unless \(q_{\mathrm lo}>s_{\mathrm hi}\). If \(q_{\mathrm lo}\le s_{\mathrm hi}\), the box contains the Bernoulli corner \(q=s=s_{\mathrm hi}\) (when \(s_{\mathrm hi}\le q_{\mathrm hi}\)) or \(q=s=q_{\mathrm hi}\) (when \(q_{\mathrm hi}<s_{\mathrm hi}\)), where \(P_K=q\). In that case the two-moment polynomial \(U\) gives no improvement over the direct double-positive bound: the uncertainty in \(q\) supports a Bernoulli law whose all-\(K\) probability equals the upper endpoint.

Two moments improve the upper bound only when \(q\) is known better than \(s\), i.e. \(q_{\mathrm lo}>s_{\mathrm hi}\). Then \(q=s_{\mathrm hi}\) is infeasible, and one may use the one-dimensional problem \(\max_{q\in[q_{\mathrm lo},q_{\mathrm hi}]}U(q,s_{\mathrm hi})\). This is the finite-sample form of the identification statement: the second moment is useful when \(q\) is pinned down by independent information, not when both moments are estimated from the same labels.

**Remark 10.4.1 (half-width crossing, not a guarantee).** If the two intervals are Hoeffding intervals at level \(\alpha/2\) each, the half-width is
$$
\varepsilon=\sqrt{\frac{\log(4/\alpha)}{2n}}.
$$
The condition \(\varepsilon<(q-s)/2\), equivalently
$$
n>\frac{2\log(4/\alpha)}{(q-s)^2},
$$
makes the worst-case half-width smaller than half the true gap. It does **not** guarantee \(q_{\mathrm lo}>s_{\mathrm hi}\), because \(\hat q\) and \(\hat s\) fluctuate around \(q\) and \(s\). At \(\alpha=0.05\), the crossing values are 609 for \((q,s)=(0.20,0.08)\), 390 for \((0.50,0.35)\), and 304 for \((0.75,0.58)\):

| \(q\) | \(s\) | \(q-s\) | half-width crossing \(n\) |
|---:|---:|---:|---:|
| 0.20 | 0.08 | 0.12 | 609 |
| 0.50 | 0.35 | 0.15 | 390 |
| 0.75 | 0.58 | 0.17 | 304 |

A synthetic check makes the distinction concrete. For the three-point law with \(q=0.20\), \(s=0.08\), \(K=10\), 4000 repetitions, the empirical separation probability is:

| \(n\) | \(P(q_{\mathrm lo}>s_{\mathrm hi})\) |
|---:|---:|
| 450 | 0.1125 |
| 609 | 0.47 |
| 800 | 0.91875 |
| 1000 | 0.9955 |

Thus 609 is a design midpoint, not a high-probability guarantee; about 800 cases are needed for 0.91875 separation in this design, and 1000 cases for 0.9955. The values 609/390/304 should be read as half-width crossings, not as sample sizes at which separation is assured.

**Proposition 10.5 (exact separation design).** Let \(d=q-s=P(Y_1=1,Y_2=0)\). Then
$$
n(\hat q-\hat s)=\sum_{i=1}^n Y_{1i}(1-Y_{2i})\sim\mathrm{Binomial}(n,d).
$$
With Hoeffding intervals at level \(\alpha/2\), \(q_{\mathrm lo}>s_{\mathrm hi}\) holds if and only if
$$
K_n>\sqrt{2n\log(4/\alpha)},
\qquad K_n\sim\mathrm{Binomial}(n,d).
$$
Consequently, the minimal \(n\) for separation probability at least \(1-\beta\) is the smallest \(n\) with
$$
P\!\left(\mathrm{Binomial}(n,d)>\sqrt{2n\log(4/\alpha)}\right)\ge1-\beta.
$$

At \(\alpha=0.05\), this exact calculation gives:

| \(d=q-s\) | \(n\) for 95% | \(n\) for 99% |
|---:|---:|---:|
| 0.12 | 840 | 943 |
| 0.15 | 555 | 633 |
| 0.17 | 437 | 497 |

For \(d=0.12\), the exact 95% design uses 840 cases, not the half-width crossing 609; the crossing point is useful only as a lower bound on the design effort. The exact calculation is discrete and uses the binomial survival function, so it replaces the earlier "sufficient threshold" language.

**Numerical check (synthetic).** We generated \(n\) duplicated cases from a three-point law with \(q=0.2\), \(s=0.08\), \(K=10\), and true \(P_K=0.0285748028\). The band covered the truth in every one of 400 repetitions at each \(n\). The width, however, is the price:

| \(n\) | coverage | mean band width |
|---:|---:|---:|
| 25 | 1.000 | 0.2000 |
| 50 | 1.000 | 0.1999 |
| 100 | 1.000 | 0.1961 |
| 200 | 1.000 | 0.1729 |
| 1000 | 1.000 | 0.1146 |

At \(n=25\) the band is essentially the one-moment interval (0.2000); even at \(n=1000\) it is 0.1146, about twice the known-\(s\) width 0.0588. Duplicated labels buy the second moment only when \(n\) is large enough to shrink the \(s\)-uncertainty below the structural gap. This is a synthetic null check with \(q\) known, not real duplicated-label data.

The Hoeffding interval is not the only choice. Replacing it with an exact Clopper–Pearson interval for the binomial \(s\) gives a tighter band at every \(n\), with coverage between 0.9975 and 1.000:

| \(n\) | Clopper–Pearson width | Hoeffding width |
|---:|---:|---:|
| 25 | 0.1915 | 0.2000 |
| 50 | 0.1720 | 0.1999 |
| 100 | 0.1430 | 0.1961 |
| 200 | 0.1187 | 0.1729 |
| 1000 | 0.0840 | 0.1146 |

The exact interval helps from about \(n=50\); at \(n=25\) it is still close to the one-moment interval, and at \(n=1000\) it is 1.43 times the known-\(s\) width. The conservative worst-corner step remains, so these widths are still upper bounds on the useful band.

**Procurement consequence.** A *known* second moment is a priced substitute for validation labels, not a free observation. By Proposition 8.1, that knowledge cannot come from the same one-label-per-case data; the table is conditional on an external structural assumption. For \(K=10\), \(\alpha=0.05\), and threshold \(\tau=q/10\), the one-moment budget is \(n_1=\log(8/\alpha)/(2(\tau-q^K)^2)\). The second moment removes that budget only when \(s\) reaches the critical value \(s_{\mathrm cert}\):

| \(q\) | \(\tau\) | \(s_{\mathrm cert}\) | one-moment labels |
|---:|---:|---:|---:|
| 0.20 | 0.020 | 0.1552 | 6344 |
| 0.50 | 0.050 | 0.3875 | 1056 |
| 0.75 | 0.075 | 0.58078125 | 7267 |

Below \(s_{\mathrm cert}\), the second moment narrows the interval but the action remains an audit. If \(s\) is only bounded rather than known, the interval is a sensitivity object and no label saving is claimed.

### 5.2 A tail-mass cap

The support bound replaces the upper endpoint $1$ by $u$. A tail-mass cap is more delicate: putting all the allowed mass at $1$ is not optimal.

**Theorem 11 (tail-cap support, strict cap).** Let $0<t<1$, $0<\beta<1$, $K\ge3$, and assume

$$
\beta\le q\le\beta+(1-\beta)t,\qquad
(q-\beta)^2\le(1-\beta)(s-\beta)\le t(q-\beta).
$$

Let

$$
\mu=\beta\delta_1+m_t\delta_t+m_a\delta_a
$$

be the three-point law with mean $q$ and second moment $s$, where $a,m_t,m_a$ are given by Proposition 12. Then $\mu$ maximizes $\mathbb E[Q^K]$ over all laws with those moments and $P(Q>t)\le\beta$. The maximum is

$$
\beta+m_t t^K+m_a a^K.
$$

*Proof.* Let $g$ be the quadratic with $g(a)=a^K$, $g^{\prime}(a)=Ka^{K-1}$, $g(t)=t^K$. On $[0,t]$, the Hermite error has the sign $(x-a)^2(x-t)\le0$, so $g\ge x^K$. On $[t,1]$, $h=x^K-g$ is convex, hence $h(x)\le\max\{h(t),h(1)\}=c$; thus $g+c\ge x^K$ on $[t,1]$. For any feasible law,

$$
\mathbb E Q^K\le\mathbb Eg(Q)+cP(Q>t)\le\mathbb Eg(Q)+c\beta.
$$

The three-point law has $P(Q>t)=\beta$ and attains equality. $\square$

**Corollary 11.1 (non-strict cap).** Under the same hypothesis, the value is the supremum under $P(Q\ge t)\le\beta$. If $m_t>0$ it is not attained, because the atom at $t$ counts against the cap.

**Proposition 12 (existence of the three-point law).** Let $r=1-\beta$. There exist $a\in[0,t]$, $m_t\in[0,r]$, $m_a=r-m_t$ with the required moments if and only if

$$
\beta\le q\le\beta+rt,\qquad
(q-\beta)^2\le r(s-\beta)\le t(q-\beta).
$$

In that case

$$
a=\frac{s-\beta-(q-\beta)t}{q-t-\beta(1-t)},\qquad
m_t=\frac{q-\beta-ra}{t-a},\qquad
m_a=r-m_t.
$$

*Proof.* Condition on the mass below $1$. Its mass is $r$, mean $\mu_L=(q-\beta)/r$, second moment $\sigma_L=(s-\beta)/r$. A law on $[0,t]$ with that mean and second moment exists iff $0\le\mu_L\le t$ and $\mu_L^2\le\sigma_L\le t\mu_L$. The two-point law on $\{a,t\}$ realizes every variance in the allowed interval. $\square$

The cap result has a concrete lesson: the cap boundary $t$ enters the extremal support. A full-cap law is not the worst case. The proof is a dual certificate; the numerical scan is only a check (Appendix B).


## 6. Floor certificates and the single-moment rule

Suppose either a case is certainly failed, or its conditional failure probability is at most $1-\delta$. This is a support gap.

**Theorem 13 (floor certificate).** Assume $Q\in[0,1-\delta]\cup\{1\}$, with $\pi=P(Q=1)$, $q=\mathbb EQ$, and $P_K=\mathbb E[Q^K]$. For $K\ge2$,

$$
\pi\ge\max\left(0,\ \frac{P_K-(1-\delta)^{K-1}q}{1-(1-\delta)^{K-1}}\right).
$$

Also $\pi\le P_K$.

*Proof.* On $Q<1$, $Q^K\le(1-\delta)^{K-1}Q$. Hence $P_K\le\pi+(1-\delta)^{K-1}(q-\pi)$. Rearranging gives the bound. $\square$

**Corollary 13.1 (gap needed).** For a target floor mass $\pi_0>0$ with $q>\pi_0$ and $P_K\ge\pi_0$, the support gap certifies $\pi\ge\pi_0$ iff

$$
\delta\ge\delta^{*}
=1-\left(\frac{P_K-\pi_0}{q-\pi_0}\right)^{1/(K-1)}.
$$

**Theorem 14 (multi-moment floor certificate).** Under the same support gap, for every $1\le j<K$,

$$
\pi\ge\max\left(0,\ \frac{P_K-(1-\delta)^{K-j}P_j}{1-(1-\delta)^{K-j}}\right).
$$

*Proof.* On $Q<1$, $Q^K\le(1-\delta)^{K-j}Q^j$. The same rearrangement applies. $\square$

**Proposition 15 (single-moment sufficiency).** For any finite set $J\subseteq\{1,\dots,K-1\}$ of observed moments, the certified floor is

$$
\pi_{\mathrm cert}(J)=\max_{j\in J}B_j,\qquad
B_j=\max\left(0,\ \frac{P_K-(1-\delta)^{K-j}P_j}{1-(1-\delta)^{K-j}}\right).
$$

Hence an optimal certificate uses only $j^{*}=\arg\max_j B_j$; if moment $j$ costs $c_j$, the cost-effective choice is $j^{*}=\arg\max_j B_j/c_j$. Adding a non-maximizing moment has zero marginal certificate value.

This is the positive side of the cost ladder: for the floor target, active certification is a ranking problem, not a subset-selection problem.


## 7. Selection is maximally expensive

Now the target is the identity of the best candidate subset, not a single probability.

**Theorem 16 (selection non-identifiability).** Fix $K\ge4$ and $1\le r\le K-2$. There exist two joint laws with identical $r$-order marginals but different risk-optimal subsets of size $r+1$. Hence no selector that sees only $O_r$ can certify the optimal subset.

*Proof.* Start at the uniform atom law, where all candidates tie. Choose two distinct candidates $U,V$, and perturb by

$$
a^{\prime}=a+\varepsilon z^U-\varepsilon z^V,
$$

where $z^U,z^V$ are the localized alternating vectors of Theorem 6. Both preserve all marginals of order at most $r$. The risks of $U$ and $V$ move in opposite directions, so the argmin flips for small $\varepsilon>0$. $\square$

**Corollary 16.1.** Under low-order observations, a selector should report a candidate set or a risk interval, not a single optimal subset.

### 7.1 One marginal is not enough

**Theorem 17 (single-marginal selection non-identifiability).** Let $K\ge4$, $1\le r\le K-2$, and let $U$ be any $(r+1)$-subset. There are two laws with the same $p_U$ but different sets of minimizers of $p_S$ over all $(r+1)$-subsets. Hence one order-$(r+1)$ marginal cannot certify the optimal subset.

*Proof.* Choose distinct candidates $S,T\ne U$ with $A=S\cap T\ne\varnothing$. Let

$$
a^{(0)}_U=\delta,\quad a^{(0)}_A=1-\delta,
$$

and

$$
a^{(1)}_U=\delta,\quad a^{(1)}_A=1-\delta-\varepsilon,\quad a^{(1)}_S=\varepsilon.
$$

Both have $p_U=\delta$. Under $a^{(0)}$, $p_S=p_T=0$; under $a^{(1)}$, $p_S=\varepsilon$ while $p_T=0$. The minimizer sets differ. The symmetric construction with $T$ in place of $S$ shows both candidates are possibly optimal under the same $p_U$. $\square$

**Theorem 18 (multi-marginal obstruction).** Let $\mathcal U$ be any family of observed $(r+1)$-subsets. Suppose there is a candidate $S\notin\mathcal U$ such that no observed $U\in\mathcal U$ satisfies $U\subseteq S$. Then two laws with identical observed marginals have different minimizer sets.

*Proof.* Choose $T\ne S$, let $A=S\cap T$, and set $\mu^{(0)}=\delta_A$, $\mu^{(1)}=(1-\varepsilon)\delta_A+\varepsilon\delta_S$. Every observed $U$ has the same marginal under both laws by the "no observed subset inside $S$" condition. Under $\mu^{(0)}$, $S$ is a minimizer; under $\mu^{(1)}$, its risk is $\varepsilon>0$, so it is not. $\square$

**Corollary 18.1 (maximal order needs every marginal).** For $r=K-2$, if one order-$(K-1)$ marginal is missing, selection is not identified. All $K$ order-$(K-1)$ marginals are necessary and sufficient.

### 7.2 The exact count

**Theorem 19 (all candidate marginals are necessary).** Let $K\ge2$, $1\le r\le K-2$, and let $C$ be the number of (r+1)-subsets. Exact selection is identified for every compatible law if and only if all $C$ candidate marginals $p_S$ are observed.

*Proof.* Sufficiency is immediate. For necessity, let $S$ be unobserved and start at the uniform atom law $a^{*}=2^{-K}\mathbf 1$, where all candidates tie. The vectors $e_U$ are rows of the Boolean zeta matrix, which is invertible. Let $\mathcal F$ contain $e_U$ for every observed $U$, $e_T$ for every candidate $T\ne S$, and $e_\varnothing$. There is $v$ with $\langle v,e_F\rangle=0$ for all $F\in\mathcal F$ and $\langle v,e_S\rangle=1$. For small $t>0$, $a^\pm=a^{*}\pm t v$ are probability laws with the same observed marginals and the same risks for all $T\ne S$, but $p_S$ changes by $\pm t$. At $a^+$, $S$ is worst; at $a^-$, $S$ is uniquely best. The argmin differs. $\square$

**Corollary 19.1 (adaptive lower bound).** Any adaptive policy that guarantees the exact minimizer must query at least $C$ candidate marginals in the worst case. $C$ non-adaptive candidate queries suffice.

*Proof.* The adversary answers every query as $a^{*}$. After fewer than $C$ candidate queries, some $S$ is unqueried; the same $v$ gives two laws consistent with the entire transcript but with different minimizers. A correct policy would have to output both. $\square$

### 7.3 Symmetry buys observations back

**Theorem 20 (symmetry orbit count).** Let $G\le S_K$ act on candidates and let $\mathcal P_G$ be the $G$-invariant laws. Let $N_G$ be the number of $G$-orbits of candidate subsets. If observations are orbit-closed, then for $N_G\ge2$, the argmin set is identified for every law in $\mathcal P_G$ iff at least one candidate marginal per orbit is observed; the minimal number is $N_G$. If $N_G=1$, every candidate has the same risk, the argmin set is the whole candidate set, and zero observations suffice.

*Proof.* Sufficiency follows from invariance. For necessity, let $E_O=\sum_{S\in O}e_S$ be the orbit-sum functional. Distinct orbit sums are independent. If orbit $O$ is unobserved, choose $v$ with $\langle v,E_O\rangle=1$ and zero on the other observed/other-orbit sums and on $e_\varnothing$; average over $G$. For small $t$, the $G$-invariant laws $a^{*}\pm t\bar v$ have the same observations but different argmins. $\square$

Full exchangeability gives $N_G=1$ and trivial selection. The trivial group gives $N_G=C$ and recovers Theorem 19.


## 8. Candidate sets, budgets, and active observation

The exact possibly-optimal set is

$$
\mathcal S^{*}=\left\{S:\ \exists a\in\mathcal P_r\text{ with }a_S\le a_{S^{\prime}}\text{ for every feasible }S^{\prime}\right\}.
$$

**Proposition 21 (membership LP).** For each fixed $S$, membership $S\in\mathcal S^{*}$ is a linear feasibility problem, hence decidable by one LP. The interval relaxation $\underline p_S\le\min_{S^{\prime}}\overline p_{S^{\prime}}$ is necessary but not sufficient: the bounds may be attained at different laws.

The operational reading: a low-order selector should output $\mathcal S^{*}$, not a single subset.

**Theorem 22 (budgeted selection remains non-identifiable).** Fix $K\ge4$, $1\le r\le K-2$, costs $c_S>0$, and a budget $B$. If at least two candidates are budget-feasible, there are two laws with identical $r$-order marginals but different budget-optimal subsets.

*Proof.* The alternating perturbation of Theorem 16 flips the ranking of two budget-feasible candidates while preserving all marginals of order at most $r$. $\square$

A numerical illustration ($K=4,r=2$, seed 1) shows the exact set has three triples while the interval relaxation accepts four; the extra triple $(0,1,3)$ is interval-only. The smallest competitor upper bound is $0.061991516$, below the extra triple's true risk $0.120758599$, so the interval test passes even though no compatible law makes it optimal. This is one illustration, not a theorem (Appendix B).

Budgets can expand the candidate set. With illustrative costs, the budgeted exact set at $B=1.5$ includes $(0,1,3)$ but not $(0,1,2)$; at $B=3.0$ the exact set returns to the unconstrained three triples. Thus $\mathcal S_B^{*}$ is not monotone in $B$, and a budgeted selector cannot be built by filtering the full-budget set (Appendix B).

Active observation has the same target dependence. In the seed-1 law, observing any single triple leaves the exact set at three; observing $(0,2,3)$ lowers the all-fail width from $0.071320655$ to $0.022559122$, while observing $(0,1,3)$ leaves the width unchanged. The all-fail event drives the width to zero but leaves the exact set at three. Shrinking a risk interval and shrinking a candidate set are different objectives (Appendix B).


## 9. Distribution shift

The results so far are for a fixed population. A deployed population may differ. The simplest statement uses total variation (TV).

Let $P$ be the source law, $Q$ the target law, and suppose the total-variation distance between them is at most $\delta$. For every candidate $S$, $|P(S)-Q(S)|\le\delta$.

**Theorem 23 (TV-shift regret bound).** Let $[p_S^-,p_S^+]$ be the source interval for candidate $S$, and let $S^{*}$ be a candidate with the smallest source upper endpoint $p_S^+$. Then:

(i) $Q(S)\in[p_S^- -\delta,\ p_S^+ +\delta]$ for every candidate $S$;

(ii) $Q(S^{*})\le\min_T Q(T)+2\delta$;

(iii) if $p_S^+ +\delta<\min_{T\ne S}(p_T^- -\delta)$, then $S$ is the unique target-optimal candidate; if $p_S^- -\delta>\min_T(p_T^+ +\delta)$, then $S$ cannot be target-optimal.

*Proof.* (i) is the TV Lipschitz bound. For (ii), $p_{S^{*}}^+\le p_T^+$, so $Q(S^{*})\le p_{S^{*}}^+ +\delta\le p_T^+ +\delta\le Q(T)+2\delta$. The dominance conditions add and subtract $\delta$. $\square$

The factor $2$ is the price of not knowing the target law, and on the upper side it is the whole price: the bound in (i) is attained, so no sharper statement is available without further assumptions. On the lower side the same bound is loose whenever the source lower endpoint sits below $\delta$, because the target probability cannot fall below zero. Writing $L$ and $U$ for the source endpoints of the all-fail target, the honest target range under a total-variation shift of at most $\delta$ is exactly

$$\big[\max(0,\,L-\delta),\ U+\delta\big],$$

and both endpoints are attained. That is a computation, not an estimate: form one linear program over the source law $p$, the target law $p^{\prime}$ and slacks $z\ge|p-p^{\prime}|$, constrain the source to the observed marginals, tie the two laws by $\sum_i z_i\le 2\delta$, and optimise the target entry of $p^{\prime}$. Over 100 randomly drawn sources and four values of $\delta$ the computed range matched the closed form to $10^{-12}$ in every case, and the unclipped lower endpoint was strict in 35 of the 100.

The theorem does not estimate $\delta$, identify the target, or handle group-conditional or covariate shift. It prices a shift that is already known up to total variation, and it says that the price is exact.


## 10. Finite samples: from a population interval to a statement about data

Every interval so far treats the report as exact. A team counts cases and reports frequencies. Two questions follow, and neither is answered by the population results: does the interval still cover the truth, and how much wider does an honest interval have to be?

**The recipe.** Take the reported marginals and, for each cell of each reported marginal, form a Clopper--Pearson interval at level $\alpha/M$, where $M$ is the number of cells over all reported marginals. With probability at least $1-\alpha$ the true marginal lies inside every one of those intervals at once. Then solve the same linear program, with the box written as two-sided inequalities $p_S^- \le \sum_{x\in S\text{-cell}} p(x) \le p_S^+$ in place of the equalities.

**Why it is valid.** Write $F(\text{box})$ for the set of laws compatible with the box and $F(\text{report})$ for the set compatible with the reported values. If the report lies inside the box then $F(\text{report}) \subseteq F(\text{box})$, so

$$L(\text{box}) \le L(\text{report}) \le P_K \le U(\text{report}) \le U(\text{box}).$$

The whole argument is containment and monotonicity: a larger feasible set can only widen the range of a linear functional. The probability statement is carried entirely by the box, and the linear program is deterministic.

**What it costs.** On three binary members, first- and second-order reports, $n=400$ cases and 600 replicates, using the reported frequencies as if they were exact gives an interval that contains the true all-fail probability $0.605000$ of the time, not $0.95$. The box version covers $1.000000$ of the time. Median width goes from $0.035000$ to $0.163964$, an inflation of $4.684684$.

**Reading.** At a few hundred cases the report's own sampling error is larger than the identification gap, so the sharper of the two intervals is the less useful one: it is narrow and it is wrong about one time in three. The identification gap becomes the binding constraint only once the box is narrow compared with the interval it propagates into, and the ratio of the two widths is the quantity that says when. This is the same comparison that Section 15 of the companion paper makes on real cohorts, and it is the reason a deployment report should carry the sample size next to the interval.

**The box does not have to be Bonferroni.** Only simultaneous containment is used, so any box with a $1-\alpha$ guarantee will do, and a better box buys a narrower certified interval at no cost in coverage. Bonferroni pays $\alpha/M$ on every cell, which is wasteful when the cells are far from independent of one another.

A replacement that needs no modelling. Resample the reported cell counts, recompute every cell proportion, and record the largest absolute deviation across cells. Take the $1-\alpha$ quantile of that maximum over replicates as a common radius $c$ and use the box $[\hat p_S - c,\ \hat p_S + c]$ intersected with $[0,1]$. This is the sup-norm bootstrap, and it calibrates the multiplicity directly instead of dividing $\alpha$.

Two details matter for this to work. The box is built only on the non-redundant cells of each marginal: within one marginal the cells sum to one, so one cell is implied by the others, and the implied cell absorbs any slack. Constraining the redundant cell too forces an extra inequality that the data cannot satisfy, and the repair that follows drives cells to the extreme of their range. The box enters the linear program as inequalities only; adding the reported value back as an equality pins every cell and makes the box do nothing.

**What the tighter box is worth.** Same setting as above, 300 replicates instead of 600, $n=400$, nominal level $0.05$: the median certified width falls from $0.241980$ with Bonferroni to $0.195510$ with the bootstrap box, a ratio of $0.807962$, about one fifth narrower. Coverage is $1.000000$ and $0.996667$ respectively, both above $0.95$. The median calibrated radius is $0.039208$. So a fifth of the certificate width at this sample size was the price of dividing $\alpha$ evenly, not the price of not knowing the law.

**A failed first attempt, recorded because it is instructive.** The first version built the box on all cells including the redundant one and repaired inconsistency by rescaling each marginal. Some replicates ended with the repaired upper bounds at $1$ for every cell of a marginal, so the box collapsed to the whole simplex and the certified width jumped to $0.921375$, nearly four times the Bonferroni width and in the wrong direction. The moral is that a box carries a feasibility structure, and a repair step that ignores it can destroy the very thing being measured.

**Order, or more cases?** The two ways to narrow a certificate meet at a computable point. At order $r$ the width separates into a population gap and a sampling term,

$$W_r(n) = g_r + \frac{c_r}{\sqrt n} + o(n^{-1/2}),$$

where $g_r$ is the width with exact marginals and $c_r$ is set by the number of cells the box must cover. A higher order lowers $g_r$ and raises $c_r$, since more cells must be covered at once. Setting $W_r(n) = W_{r^{\prime}}(n)$ for $s > r$ gives

$$n^{*} = \left(\frac{c_{s} - c_r}{g_r - g_{s}}\right)^2 .$$

Below $n^{*}$ an extra hundred cases buys more than an extra order; above it the ordering reverses, and the reversal is permanent because the gap difference does not shrink.

**The numbers for three binary members.** With the all-fail target, $g_1 = 0.154200$ and $g_2 = 0.017646$, while $c_1 = 0.956480$ and $c_2 = 1.681240$. The crossing is at $28$ cases, which is smaller than the sample sizes at which anyone would report a certificate. Measured widths confirm the ordering above it: at $800$ cases the first order gives $0.191500$ and the second gives $0.078781$, and at twice the crossing the same ordering holds ($0.247222$ against $0.175000$). The $1/\sqrt n$ form is a large-sample statement, and it fails at the low end: at $14$ cases the measured second-order width is $0.412500$, well below the $0.467$ the fit predicts, because the box is then wide enough that both widths approach the trivial range and the gap difference stops mattering.

**Reading.** The decision rule is cheap to apply: estimate $g_r$ by solving the linear program at the reported rates, estimate $c_r$ from the box, and compare against the sample size in hand. If $n < n^{*}$, spend on cases; if $n > n^{*}$, spend on the report. The rule also says when neither works: when $g_r = g_{s}$ for every order up to the top, the gap does not close and the only useful purchase is the top order itself.

**On three medical cohorts.** The rule says something specific about the ensembles that exist here, where four frozen models disagree on the same slides.

| Cohort | Cases | All-fail | $g_1$ | $g_2$ | $g_3$ |
|---|---|---|---|---|---|
| colorectal A | $7180$ | $0.001114$ | $0.003621$ | $0.001811$ | $0.000139$ |
| colorectal B | $9000$ | $0.005556$ | $0.013000$ | $0.007667$ | $0.001222$ |
| patch collection | $7180$ | $0.005292$ | $0.015599$ | $0.009331$ | $0.001393$ |

**Table 1.** Identification gap on three cohorts of four frozen models, at orders one, two and three.

| Cohort | $W_1$ | $W_2$ | $W_3$ | $n^{*}$ |
|---|---|---|---|---|
| colorectal A | $0.005011$ | $0.004162$ | $0.004162$ | $2026$ |
| colorectal B | $0.015401$ | $0.011564$ | $0.010728$ | $709$ |
| patch collection | $0.018389$ | $0.013849$ | $0.011766$ | $545$ |

**Table 2.** Certified width at the cohort's own sample size, and the crossing point between the first two orders.

All three cohorts sit far past their crossing points, so at these sizes the second order is the better purchase, and the answer is not close: at six to ten thousand cases the crossing lies between five hundred and two thousand. The gaps fall by an order of magnitude per step, which is why the crossing is low. What the two tables then show is the ceiling. On the first cohort the third order buys nothing at all, the width is flat at $0.004162$, because the gap it removes, $0.001811 \to 0.000139$, is smaller than the sampling term its four extra cells add. On the other two cohorts the third order still pays, but by eight and fifteen percent rather than by an order of magnitude.

**So the practical rule has a top.** Past the crossing, a report is worth buying, but each further order buys less, and the sequence terminates on its own: the order at which the width stops falling is the order at which the sampling box, not the identification gap, sets the price. A team that wants to keep narrowing beyond that point is not choosing between two purchases any more; it has to buy cases.

**The crossing is a forecast, so we tested it at another size.** Everything above is read off one sample size per cohort. Taken seriously, $n^{*}$ says what happens elsewhere: at two thousand cases the second order should be a near tie on the first cohort, whose crossing sits at $2026$, and clearly ahead on the other two. We measured it. One detail decides whether the test means anything: the two widths must be computed from the same draw. Drawing separately for each order puts two independent sampling errors into the difference, and at these sizes that noise is larger than the effect, the first version of this test produced gains that wandered between $-0.238$ and $+0.137$ with no order at all. Pairing the draws removes it.

| Cohort | 1000 | 2000 | 4000 | 7180 | $n^{*}$ |
|---|---|---|---|---|---|
| colorectal A | $0.000000$ | $0.029019$ | $0.131237$ | $0.142564$ | $2026$ |
| colorectal B | $0.060702$ | $0.123033$ | $0.190161$ | $0.215273$ | $709$ |
| patch collection | $0.081322$ | $0.164608$ | $0.212185$ | $0.259819$ | $545$ |

**Table 3.** Relative gain from the second order over the first, at four sample sizes, measured on paired draws.

**What the test says.** Two things, one of which we had backwards. The gain *grows* with the sample size and is zero at the crossing, so more data does not make the second order less useful, it makes it more useful, because the box shrinks and the identification gap is all that is left. The measured crossing on the first cohort falls between one thousand and two thousand cases, against a formula that says $2026$: right to within a factor of two in $n$, which is the accuracy a two-term expansion should be trusted with, and no better. The other two cohorts are consistent with the same picture, both already well past their crossings at every size tested.

**Does the gain survive more cases?** A single sample size cannot say, and the interesting failure mode is a saving that vanishes exactly when the interval is worth quoting. Table 4 repeats the comparison at three sample sizes, with the same members and reports.

| Cases | Bonferroni width | Calibrated width | Ratio | Coverage |
|---|---|---|---|---|
| 200 | $0.301704$ | $0.230083$ | $0.762614$ | $1.000000$ |
| 400 | $0.228026$ | $0.190562$ | $0.835705$ | $1.000000$ |
| 800 | $0.191977$ | $0.159917$ | $0.832998$ | $1.000000$ |

**Table 4.** Certified width under the two boxes at three sample sizes, with the ratio of the calibrated width to the Bonferroni width.

The saving is largest where the interval is widest: about a quarter of the certificate at $n=200$, settling near a sixth once a few hundred cases are in hand, and flat between $400$ and $800$. Coverage is $1$ at every size for both boxes. The practical reading is that dividing $\alpha$ evenly is a bad bargain precisely when a team is short of data, and that calibration is not something to defer until the cohort is large.

**Reported frequencies are not the only input.** The recipe needs the counts, not just the rates, to form either box; a report that gives rates to two decimals and no sample size cannot be turned into a coverage statement. Section 15 of the companion paper measures the same comparison on six real cohorts and finds the ratio of the two widths crossing one, which is the point at which collecting more cases stops helping and collecting a higher order starts.

## 11. Scope of the claims

| Object | Information needed | Result |
|---|---|---|
| All-fail risk | $O_r$ | Sharp LP interval; closed forms for $r=1$, $K=3,r=2$ |
| All-fail risk | $O_{K-1}$ | Still an interval; width at least $A_++A_-$; exact at $K-1$ |
| All-fail risk, exchangeable | one moment | $q^K\le P_K\le q$ |
| All-fail risk, exchangeable | two moments | Sharp interval with Hermite certificate |
| All-fail risk, support bound | two moments + $Q\le u$ | Sharp bounded-support interval |
| All-fail risk, tail cap | two moments + $P(Q>t)\le\beta$ | Three-point extremal law |
| Floor | one moment + support gap | One-moment certificate; single-moment rule |
| Selection | all $C$ candidate marginals | Necessary and sufficient, even adaptively |
| Selection, symmetry $G$ | one marginal per $G$-orbit | Orbit count $N_G$ |
| Selection, budget | $O_r$ | Still non-identifiable |
| Target risk under shift | source interval, each endpoint $\pm\delta$ | $2\delta$-optimal source-upper-bound rule |

**Open problems.**

- Finite-sample coverage beyond a simultaneous box. Section 10 gives a valid interval from a box; the optimal width under a fixed sample size, and the choice of box that minimises it, are open.
- Budgeted or approximate selection under general restricted law classes. Exact selection is settled; the minimax width with fewer than $C$ queries is open.
- General $r$-moment tail geometry for $r\ge3$. Two moments and the tail-cap theorem are complete; higher moments are open.
- Distribution shift beyond total variation: estimating $\delta$, sharp target intervals, group-conditional or covariate shift, and shift-aware active observation.
- Any universal decay law.


## 12. Discussion

The cost ladder is the practical contribution. A floor certificate is cheap: one moment plus a support gap. Exact selection is maximally expensive: every candidate marginal is necessary, even if the policy is adaptive. A symmetry assumption can buy observations back, and a TV shift adds a $2\delta$ tax. These are not competing theories; they are prices for different certification targets.

Low-order diversity cannot certify a high-order failure risk. A single marginal cannot certify a selection. A budget can expand the candidate set. A cap on the tail mass moves the extremal support to the cap boundary. These facts change what a deployment report contains: not only a point estimate, but the observed statistics, the compatible interval, the candidate set, and the assumptions that would close the gap.

The interval is a population object, the law class is finite and binary, and the selection results concern exact certification rather than the best approximate decision at a fixed budget. The shift result is a Lipschitz bound; modelling how a target differs, and estimating the distance, are the natural next steps.


## Appendix A. Proof notes

The proofs of Theorems 1, 4, 5, 6, 7, 10, 11, 13, 14, 17, 18, 19, 20, and 23 are given in the main text or in the research note `paperD_highorder_note.md`. The research note contains the full derivations, the numerical checks, and the provenance receipts. This appendix records only the two constructions that are easiest to lose in a summary.

**A.1 The alternating vector at $K=4$.** The vector is $+1$ on the full set, $-1$ on triples, $+1$ on pairs, $-1$ on singletons, $+1$ on the empty set. For the uniform atom law and $\varepsilon=0.01$, the top atom moves from $0.0625$ to $0.0725$, while every proper marginal is unchanged and the minimum atom remains $0.0525$.

**A.2 The selection perturbation.** The uniform law $a^{*}=2^{-K}\mathbf 1$ makes all candidates tie. The perturbation $v$ is chosen to vanish on every observed candidate, every other candidate, and the total mass, while pairing with the unobserved candidate. The two laws $a^{*}\pm tv$ have the same observations and different argmins. This is the common engine behind Theorems 17–19 and Corollary 19.1.


## Appendix B. Numerical illustrations and provenance

All numerical illustrations in this paper are checks or examples, not empirical estimates. They are recorded in the research note with receipts and claims.

| Illustration | Claim |
|---|---|
| $K=4$ alternating witness, LP widths | `claim_262b9cc318c9` |
| Tail ambiguity with two moments | `claim_23fa89006e96` |
| Sharp two-moment benchmark | `claim_09fd078b6323` |
| Two-moment stress test | `claim_528df7906333` |
| Bounded-support check | `claim_2840b326e017` |
| Tail-cap counterexample | `claim_5d21ad8aeac5` |
| Tail-cap scan | `claim_0952a2bd40c8` |
| Selection interval example | `claim_42a954800aae` |
| Active observation example | `claim_0b1093846394` |
| Budget example | `claim_4e3493cbfe51` |
| Budgeted active example | `claim_d2a7e0c65486` |
| Single-marginal check | `claim_6be253a5deb0` |

The provenance ledger is the source of truth for the numbers. A number that is not in a receipt is not used as an empirical claim in this paper.


## References

Breiman, L. (1996). Bagging predictors. *Machine Learning*, 24(2), 123–140.

Fréchet, M. (1951). Sur les tableaux de corrélation dont les marges sont données. *Annales de l'Université de Lyon*, 14, 53–77.

Hoeffding, W. (1963). Probability inequalities for sums of bounded random variables. *Journal of the American Statistical Association*, 58(301), 13–30.

Karlin, S., and Studden, W. J. (1966). *Tchebycheff Systems: With Applications in Analysis and Statistics*. Interscience.

Kuncheva, L. I., and Whitaker, C. J. (2003). Measures of diversity in classifier ensembles and their relationship with the ensemble accuracy. *Machine Learning*, 51(2), 181–207.

Manski, C. F. (2003). *Partial Identification of Probability Distributions*. Springer.

Vovk, V., Gammerman, A., and Shafer, G. (2005). *Algorithmic Learning in a Random World*. Springer.
