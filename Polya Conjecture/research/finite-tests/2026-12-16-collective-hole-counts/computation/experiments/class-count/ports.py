"""The port credit for families of holes (theory/notes/0009): finite-difference checks.

Usage:
    python3 ports.py identity    [R h r d E trials]   # the identity on random subsets
    python3 ports.py certificate [R h r d E]          # the one-check product certificate
    python3 ports.py worst       [R h r d E starts]   # the true worst subset, by local search
    python3 ports.py setwise     [R h r d E runs]     # the correction of each set instead of one p (note 0011)
    python3 ports.py sharpen     [R h r d E]          # directions optimized to lower p (note 0011)
    python3 ports.py variants    [R h r d E]          # more directions per hole, and split certificates (note 0011)
    python3 ports.py fills       [R h r d E trials]   # what filling one removed hole gives back (note 0011)
    python3 ports.py counts                           # what the measured losses do to the class counts

A disk of radius R carries round holes of radius r on a square lattice of
spacing d. On a square grid of step h, A = L - E I, with L the five-point
Dirichlet Laplacian of the envelope V (the disk with every hole filled),
and Z = A^{-1}. The ports of a hole are its grid nodes with a neighbour
outside it; its interior is the rest. Removing the holes of a set S kills

    kill(S) = N(V) - N(V minus S) = sum over i in S of k_i + nu(Z[ports of S]),

with k_i the count of the interior of hole i alone and nu the number of
negative eigenvalues. A weight needs need_i = E |h_i| / 4 pi per hole
(theta = 1). The product certificate picks d_i port directions per hole,
spanning W, and with p the number of nonnegative eigenvalues of W^T Z W
proves kill(S) >= sum over i in S of (k_i + d_i) - p for every S at once.
The most by which any set of removed holes can then fall short of its need
is what the margin of the envelope, E |V| / 4 pi - N(V), must pay.

identity: compares both sides of the identity on random subsets of holes.
certificate: k_i, the single-hole port counts nu(Z_ii), and two choices of
    W: the round-robin directions of note 0009 (p = 0) and the collective
    directions of note 0010 (from the negative eigenspace of Z, p > 0),
    each with its worst-subset shortfall.
worst: the least kill(S) - need(S) over subsets, by local search from
    random starts, against all holes and random halves.
setwise: the least certified slack over sets when each set S takes its own
    correction n_{>=0}(W^T Z W restricted to S), by greedy growth and
    annealing, against the single global correction.
sharpen: gradient steps on the directions of each hole to lower p.
variants: p and the shortfall for one to five directions per hole, for
    round-robin certificates that give a second direction to one class of
    holes at a time, and the size of the coupling between distant holes.
fills: in random sets of removed holes, how often filling one of them back
    adds fewer eigenvalues than its need.
counts: the interval bound of intervals.py for dense small holes, and with
    a loss c per undecided hole (the lossy rule), for a grid of c and the
    measured losses, in version 0.1 and in the square of side 1000 of
    note 0008; and the largest kappa for which a single leaf resolves each
    hole family if every completion has perimeter at most kappa times that
    of the disk of its area; the loss below which each family is a single
    leaf; and, layer by layer, which densities of removed holes force the
    leaves.

Floating point: an estimate, not a proof.
"""

from __future__ import annotations

import math
import sys
import time

import tomllib
from fractions import Fraction

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.optimize import linprog

import intervals
from spectra import count, laplacian

# Loss per hole of the collective credit, from `certificate` on the largest
# disk measured for each radius (theory/notes/0010), and a grid of losses.
LOSSES = {10: 0.75, 5: 0.48, 3: 0.33, 2: 0.14, 1: 0.16}
LOSS_GRID = (0.5, 0.1, 0.05, 0.01)
SPACING = {10: 30, 5: 15, 3: 9}


def factor(M: sp.spmatrix):
    return spla.splu(M.tocsc(), permc_spec="MMD_AT_PLUS_A", diag_pivot_thresh=0.0,
                     options={"SymmetricMode": True})


def ports_of(hole: np.ndarray) -> np.ndarray:
    """Nodes of the hole with a 4-neighbour outside it: they separate its interior from the rest."""
    out = ~hole
    near = np.zeros_like(hole)
    near[1:, :] |= out[:-1, :]
    near[:-1, :] |= out[1:, :]
    near[:, 1:] |= out[:, :-1]
    near[:, :-1] |= out[:, 1:]
    return hole & near


class Family:
    """The disk, its holes, the counts k_i and the port block Z of the inverse."""

    def __init__(self, R: float, h: float, r: float, d: float, E: float) -> None:
        t0 = time.time()
        n = int(math.ceil(R / h)) + 1
        x = np.arange(-n, n + 1) * h
        X, Y = np.meshgrid(x, x, indexing="ij")
        self.V = X**2 + Y**2 < R**2
        k = int(R // d) + 1
        centres = [(d * a, d * b) for a in range(-k, k + 1) for b in range(-k, k + 1)
                   if math.hypot(d * a, d * b) + r + 2 * h < R]
        self.holes = [(X - cx)**2 + (Y - cy)**2 <= r * r for cx, cy in centres]
        self.h, self.E, self.m = h, E, len(centres)
        self.sites = np.array([(round(cx / d), round(cy / d)) for cx, cy in centres]).reshape(-1, 2)

        idx = -np.ones(self.V.shape, dtype=np.int64)
        idx[self.V] = np.arange(self.V.sum())
        A = (laplacian(self.V, h) - E * sp.identity(int(self.V.sum()), format="csc")).tocsc()
        lu = factor(A)
        self.NV = int(np.sum(lu.U.diagonal() < 0))
        port_idx, k_i, area = [], [], []
        for H in self.holes:
            P = ports_of(H)
            port_idx.append(idx[P])
            k_i.append(count(H & ~P, h, E))
            area.append(H.sum() * h * h)
        allp = np.concatenate(port_idx)
        Z = np.zeros((len(allp), len(allp)))
        for c0 in range(0, len(allp), 400):  # solves in chunks, keeping only the port rows
            cols = allp[c0:c0 + 400]
            rhs = np.zeros((A.shape[0], len(cols)))
            rhs[cols, np.arange(len(cols))] = 1.0
            Z[:, c0:c0 + len(cols)] = lu.solve(rhs)[allp, :]
        self.Z = (Z + Z.T) / 2
        self.off = np.cumsum([0] + [len(p) for p in port_idx])
        self.k = np.array(k_i)
        self.need = E * np.array(area) / (4 * math.pi)
        self.nu = np.array([int(np.sum(np.linalg.eigvalsh(self.block(i)) < 0)) for i in range(self.m)])
        self.margin = E * self.V.sum() * h * h / (4 * math.pi) - self.NV
        print(f"R={R} h={h} r={r} d={d} E={E}: {A.shape[0]} nodes, {self.m} holes, "
              f"{len(allp) / self.m:.0f} ports per hole, N(V) = {self.NV}, "
              f"envelope margin {self.margin:.1f} [{time.time() - t0:.0f} s]")
        print(f"  per hole: k_i mean {self.k.mean():.2f}, nu(Z_ii) mean {self.nu.mean():.2f}, "
              f"single kill k_i + nu(Z_ii) mean {(self.k + self.nu).mean():.2f}, need mean {self.need.mean():.2f}")

    def block(self, i: int) -> np.ndarray:
        s = slice(self.off[i], self.off[i + 1])
        return self.Z[s, s]

    def rows(self, S: np.ndarray) -> np.ndarray:
        if not S.any():
            return np.array([], dtype=int)
        return np.concatenate([np.arange(self.off[i], self.off[i + 1]) for i in np.nonzero(S)[0]])

    def kill(self, S: np.ndarray) -> int:
        """kill(S) by the identity."""
        sel = self.rows(S)
        nu = int(np.sum(np.linalg.eigvalsh(self.Z[np.ix_(sel, sel)]) < 0)) if len(sel) else 0
        return int(self.k[S].sum()) + nu

    def direct_kill(self, S: np.ndarray) -> int:
        """kill(S) by counting the envelope with the holes of S removed."""
        mask = self.V.copy()
        for i in np.nonzero(S)[0]:
            mask &= ~self.holes[i]
        return self.NV - count(mask, self.h, self.E)


def round_robin(fam: Family, target: np.ndarray) -> tuple[np.ndarray, int]:
    """Port directions, one per hole per round, until each hole has its target.

    A hole receives the most negative direction of its block of the Schur
    complement of W^T Z W, on the complement of its chosen directions, so
    W^T Z W stays negative definite; a hole with none left stops.
    """
    Z, off, m = fam.Z, fam.off, fam.m
    W = np.zeros((Z.shape[0], 0))
    ZW = np.zeros((Z.shape[0], 0))
    Minv = np.zeros((0, 0))
    d = np.zeros(m, dtype=int)
    done = d >= target
    while not done.all():
        for i in np.nonzero(~done)[0]:
            s = slice(off[i], off[i + 1])
            C = ZW[s, :]
            S = Z[s, s] - C @ Minv @ C.T
            Wi = W[s, :][:, np.abs(W[s, :]).sum(0) > 0]
            if Wi.shape[1]:
                Q, _ = np.linalg.qr(Wi)
                P = np.eye(S.shape[0]) - Q @ Q.T
                S = P @ S @ P
            w, U = np.linalg.eigh((S + S.T) / 2)
            if w[0] >= -1e-12:
                done[i] = True
                continue
            v = np.zeros((Z.shape[0], 1))
            v[s, 0] = U[:, 0]
            W = np.concatenate([W, v], axis=1)
            ZW = Z @ W
            M = W.T @ ZW
            Minv = np.linalg.inv((M + M.T) / 2)
            d[i] += 1
            done[i] = d[i] >= target[i]
    M = W.T @ Z @ W
    p = int(np.sum(np.linalg.eigvalsh((M + M.T) / 2) >= 0))
    return d, p


def nonneg(M: np.ndarray) -> int:
    """The number of nonnegative eigenvalues of a symmetric matrix."""
    return int(np.sum(np.linalg.eigvalsh((M + M.T) / 2) >= 0)) if len(M) else 0


def collective_directions(fam: Family, target: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Port directions taken from the negative eigenspace N of Z.

    Hole i receives the top target_i eigenvectors of P_i Pi_N P_i, with P_i
    the coordinates of its ports and Pi_N the projector onto N: the
    directions in which the collective negative modes meet that hole.
    Returns d and the matrix W of the directions, hole by hole.
    """
    w, U = np.linalg.eigh(fam.Z)
    neg = U[:, w < 0]
    d = np.minimum(target, np.diff(fam.off))
    cols = [np.zeros((fam.Z.shape[0], 0))]
    for i in range(fam.m):
        s = slice(fam.off[i], fam.off[i + 1])
        _, V = np.linalg.eigh(neg[s] @ neg[s].T)
        C = np.zeros((fam.Z.shape[0], d[i]))
        C[s, :] = V[:, ::-1][:, :d[i]]
        cols.append(C)
    return d, np.concatenate(cols, axis=1)


def collective(fam: Family, target: np.ndarray) -> tuple[np.ndarray, int]:
    """The collective directions and their correction p = n_{>=0}(W^T Z W)."""
    d, W = collective_directions(fam, target)
    return d, nonneg(W.T @ fam.Z @ W)


def cap_loss(a: np.ndarray, certificates: list[tuple[np.ndarray, int]]) -> float:
    """An upper bound for max over sets T of need(T) - kill(T), where hole i
    needs a_i beyond its interior count and each certificate (d, p) credits
    max(0, d(T) - p): the linear relaxation of
    max over T of min(a(T), min over certificates of p + a(T) - d(T))."""
    m = len(a)
    rows = [np.r_[-a, 1.0]] + [np.r_[d - a, 1.0] for d, _ in certificates]
    bounds = [0.0] + [float(p) for _, p in certificates]
    c = np.r_[np.zeros(m), -1.0]
    res = linprog(c, A_ub=np.array(rows), b_ub=bounds, bounds=[(0, 1)] * m + [(None, None)])
    return float(-res.fun)


def identity(fam: Family, trials: int) -> None:
    rng = np.random.default_rng(1)
    for _ in range(trials):
        S = rng.random(fam.m) < 0.5
        print(f"  {S.sum()} holes removed: kill {fam.direct_kill(S)} by counting, {fam.kill(S)} by the identity, "
              f"need {fam.need[S].sum():.1f}")


def certificate(fam: Family) -> None:
    target = np.ceil(fam.need - fam.k - 1e-9).astype(int)
    d, p = round_robin(fam, target)
    credit = fam.k + d - fam.need
    worst = np.minimum(credit, 0).sum() - p
    print(f"  round-robin: {d.sum()} directions found, {target.sum()} targeted, sum of nu(Z_ii) {fam.nu.sum()}; "
          f"p = {p}; worst-subset deficit {worst:.1f} ({worst / fam.m:.2f} per hole)")
    a = fam.need - fam.k
    certificates = []
    for t in (target, np.maximum(target - 1, 0)):
        d, p = collective(fam, t)
        certificates.append((d.astype(float), p))
        print(f"  collective, {d.sum()} directions: p = {p}, worst-subset shortfall at most "
              f"{cap_loss(a, certificates[-1:]):.1f}")
    loss = cap_loss(a, certificates)
    print(f"  both collective certificates: worst-subset shortfall at most {loss:.1f} ({loss / fam.m:.2f} per hole); "
          f"envelope margin {fam.margin:.1f}")


def worst(fam: Family, starts: int) -> None:
    def value(S: np.ndarray) -> float:
        return fam.kill(S) - fam.need[S].sum()

    rng = np.random.default_rng(0)
    best = math.inf
    for _ in range(starts):
        S = rng.random(fam.m) < rng.uniform(0.1, 0.9)
        v, improved = value(S), True
        while improved:
            improved = False
            for i in rng.permutation(fam.m):
                S[i] = ~S[i]
                w = value(S)
                if w < v - 1e-9:
                    v, improved = w, True
                else:
                    S[i] = ~S[i]
        best = min(best, v)
    halves = [value(rng.random(fam.m) < 0.5) for _ in range(30)]
    print(f"  least kill - need found {best:.2f}; all holes {value(np.ones(fam.m, dtype=bool)):.2f}; "
          f"random halves mean {np.mean(halves):.1f}, least {min(halves):.1f}; envelope margin {fam.margin:.1f}")


def setwise(fam: Family, runs: int) -> None:
    """The product credit with the correction of each set instead of the global p.

    With the collective directions W and M = W^T Z W, every set S of
    removed holes has kill(S) >= sum over S of k_i + n_-(M[S]), so its
    certified slack is sum over S of (k_i + d_i - need_i) - n_{>=0}(M[S]).
    The least slack is searched by growing a set greedily from every
    single hole, then by annealing; it is compared with the linear
    program of the single global correction (cap_loss).
    """
    a = fam.need - fam.k
    target = np.ceil(a - 1e-9).astype(int)
    d, W = collective_directions(fam, target)
    M = W.T @ fam.Z @ W
    M = (M + M.T) / 2
    cols = np.cumsum(np.r_[0, d])
    c = fam.k + d - fam.need

    def slack(S: np.ndarray) -> float:
        sel = np.concatenate([np.arange(cols[i], cols[i + 1]) for i in np.nonzero(S)[0]] or [np.zeros(0, int)])
        return float(c[S].sum()) - nonneg(M[np.ix_(sel, sel)])

    best, best_set = math.inf, None
    for i0 in range(fam.m):
        S = np.zeros(fam.m, dtype=bool)
        S[i0] = True
        v = slack(S)
        while True:
            trials = [(slack(np.r_[S[:j], True, S[j + 1:]]), j) for j in np.nonzero(~S)[0]]
            if not trials or min(trials)[0] >= v - 1e-9:
                break
            v, j = min(trials)
            S[j] = True
        if v < best:
            best, best_set = v, S.copy()
    rng = np.random.default_rng(0)
    for run in range(runs):
        S = best_set.copy() if run == 0 else rng.random(fam.m) < 0.2
        v, T = slack(S), 1.0
        for _ in range(4000):
            j = rng.integers(fam.m)
            S[j] = ~S[j]
            w = slack(S)
            if w < v or rng.random() < math.exp(-(w - v) / T):
                v = w
            else:
                S[j] = ~S[j]
            if v < best:
                best, best_set = v, S.copy()
            T *= 0.999
    p = nonneg(M)
    print(f"  collective, {d.sum()} directions: global p = {p}, worst-subset shortfall at most "
          f"{cap_loss(a, [(d.astype(float), p)]):.1f} by the linear program; with the correction of each set, "
          f"least slack found {best:.2f} ({best_set.sum()} holes); envelope margin {fam.margin:.1f}")
    # If S -> n_{>=0}(M[S]) were submodular, it would be at most p minus the drops p - p_{all but i} over i outside S.
    full = np.ones(fam.m, dtype=bool)
    drop = np.array([p - (c[full].sum() - slack(np.r_[full[:i], False, full[i + 1:]]) - c[i]) for i in range(fam.m)])
    trials = [rng.random(fam.m) < rng.uniform(0.05, 0.95) for _ in range(100)]
    fails = sum(c[S].sum() - slack(S) > p - drop[~S].sum() for S in trials)
    print(f"  the bound that submodularity would give fails on {fails} of 100 random sets")


def sharpen(fam: Family, sweeps: int) -> None:
    """Optimizes the collective directions to lower p, by gradient steps on
    each hole's orthonormal block for a smooth count of the nonnegative
    eigenvalues of W^T Z W, sum of sigmoid(beta (mu + gamma)), at four
    sharpnesses."""
    a = fam.need - fam.k
    d, W = collective_directions(fam, np.ceil(a - 1e-9).astype(int))
    Z, off = fam.Z, fam.off
    cols = np.cumsum(np.r_[0, d])
    blocks = [W[off[i]:off[i + 1], cols[i]:cols[i + 1]].copy() for i in range(fam.m)]

    def assemble() -> np.ndarray:
        X = np.zeros_like(W)
        for i, B in enumerate(blocks):
            X[off[i]:off[i + 1], cols[i]:cols[i + 1]] = B
        return X

    p0 = best = nonneg(W.T @ Z @ W)
    for beta, gamma, lr in ((1.0, 0.2, 0.01), (3.0, 0.1, 0.01), (10.0, 0.05, 0.005), (30.0, 0.02, 0.003)):
        mom = [np.zeros_like(B) for B in blocks]
        var = [np.zeros_like(B) for B in blocks]
        for it in range(1, sweeps + 1):
            X = assemble()
            ZX = Z @ X
            mu, V = np.linalg.eigh((X.T @ ZX + ZX.T @ X) / 2)
            sg = 1 / (1 + np.exp(-np.clip(beta * (mu + gamma), -50, 50)))
            G = 2 * ZX @ ((V * (beta * sg * (1 - sg))) @ V.T)
            for i, B in enumerate(blocks):
                g = G[off[i]:off[i + 1], cols[i]:cols[i + 1]]
                g = g - B @ ((B.T @ g + g.T @ B) / 2)
                mom[i] = 0.9 * mom[i] + 0.1 * g
                var[i] = 0.999 * var[i] + 0.001 * g * g
                step = mom[i] / (1 - 0.9**it) / (np.sqrt(var[i] / (1 - 0.999**it)) + 1e-8)
                Q, R = np.linalg.qr(B - lr * step)
                blocks[i] = Q * np.sign(np.diag(R))
            if it % 100 == 0:
                X = assemble()
                best = min(best, nonneg(X.T @ Z @ X))
    print(f"  collective, {d.sum()} directions: p = {p0} as chosen, {best} after optimizing; worst-subset shortfall "
          f"at most {cap_loss(a, [(d.astype(float), p0)]):.1f}, then {cap_loss(a, [(d.astype(float), best)]):.1f} "
          f"({cap_loss(a, [(d.astype(float), best)]) / fam.m:.2f} per hole)")


def variants(fam: Family) -> None:
    """Two ways to spend directions differently, each checked with the linear program.

    More directions: the collective choice with ceil(a_i) - 1 up to
    ceil(a_i) + 3 directions per hole. Split certificates: the holes are
    split into four classes by the parity of their lattice coordinates, and
    each class gets a round-robin certificate (p = 0) aiming at ceil(a_i)
    directions on its own holes and ceil(a_i) - 1 on the others. Last, the
    part of W^T Z W that couples distant holes, which a local bound would
    have to pay as a whole.
    """
    a = fam.need - fam.k
    target = np.ceil(a - 1e-9).astype(int)
    certificates = []
    for extra in (-1, 0, 1, 2, 3):
        d, p = collective(fam, np.maximum(target + extra, 0))
        certificates.append((d.astype(float), p))
        print(f"  collective, {d.sum()} directions: p = {p} ({p / fam.m:.2f} per hole), shortfall at most "
              f"{cap_loss(a, certificates[-1:]):.1f} alone, {cap_loss(a, certificates):.1f} with the smaller ones")
    d1, _ = round_robin(fam, target - 1)
    print(f"  round-robin, one direction per hole: {d1.sum()} found for {fam.m} holes")
    split = list(certificates[:2])
    for c in range(4):
        two = (fam.sites[:, 0] % 2) * 2 + fam.sites[:, 1] % 2 == c
        d, p = round_robin(fam, np.where(two, target, target - 1))
        split.append((d.astype(float), p))
    print(f"  with four split certificates: shortfall at most {cap_loss(a, split):.1f}; envelope margin {fam.margin:.1f}")
    d, W = collective_directions(fam, target)
    M = W.T @ fam.Z @ W
    owner = fam.sites[np.repeat(np.arange(fam.m), d)]
    apart = np.hypot(*(owner[:, None, :] - owner[None, :, :]).transpose(2, 0, 1))
    for spacings in (1.5, 5.5):
        far = np.linalg.eigvalsh(np.where(apart > spacings, (M + M.T) / 2, 0))
        print(f"  the part of W^T Z W between holes more than {spacings} spacings apart: "
              f"{int(np.sum(far > 1e-12))} positive eigenvalues of {len(far)}, norm {np.abs(far).max():.1f}")


def fills(fam: Family, trials: int) -> None:
    """What filling a removed hole gives back, in random contexts.

    For a set S of removed holes and i in S, filling hole i raises the
    count by k_i + n_-(B_i), where B_i is the block of hole i in the
    inverse of Z on the ports of S (Haynsworth). The filling is
    unprofitable for the weight when that is below need_i.
    """
    rng = np.random.default_rng(1)
    total = bad = 0
    for density in (0.05, 0.2, 0.5, 0.8, 1.0):
        gains = []
        for _ in range(trials if density < 1 else 1):
            S = rng.random(fam.m) < density if density < 1 else np.ones(fam.m, dtype=bool)
            if not S.any():
                continue
            Zi = np.linalg.inv(fam.Z[np.ix_(fam.rows(S), fam.rows(S))])
            pos = 0
            for i in np.nonzero(S)[0]:
                n = fam.off[i + 1] - fam.off[i]
                B = Zi[pos:pos + n, pos:pos + n]
                pos += n
                gains.append(fam.k[i] + int(np.sum(np.linalg.eigvalsh((B + B.T) / 2) < 0)) - fam.need[i])
        gains = np.array(gains)
        total, bad = total + len(gains), bad + int(np.sum(gains <= 0))
        print(f"  {density:.0%} removed: {len(gains)} fillings, gain minus need from {gains.min():.2f}, "
              f"mean {gains.mean():.2f}; unprofitable {np.mean(gains <= 0):.1%}")
    print(f"  all: {bad} of {total} fillings unprofitable ({bad / total:.1%})")


def layers(theta: float, rho: float, r: float, d: float, loss: float) -> list[tuple[float, float]]:
    """The interval bound of intervals.py one layer at a time, for the lossy rule:
    log10 of the leaves that the sets removing a share f of the sites force."""
    m = intervals.lattice_sites(intervals.R_DISK, d)
    H, PH = math.pi * r * r, 2 * math.pi * r
    B = intervals.margin(theta, rho, math.pi * intervals.R_DISK**2, 2 * math.pi * intervals.R_DISK)
    a = 4 * math.pi * theta * loss
    b = a + theta * (H + PH) - H + rho * PH
    out = []
    for f in (0.01, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9):
        j = int(f * m)
        i = np.arange(0, j + 1, dtype=float)
        u = np.minimum(m, np.floor((B + i * b) / a))
        ok = u >= j
        bits = intervals.log2_binomial(np.float64(m), np.float64(j)) - intervals.log2_binomial(u[ok] - i[ok], j - i[ok]).max()
        out.append((f, float(bits) * intervals.LOG10_2 if ok.any() else math.inf))
    return out


def counts() -> None:
    with open(intervals.PARAMETERS, "rb") as f:
        P = {k: Fraction(v["value"]) for k, v in tomllib.load(f)["parameters"].items()}
    theta, rho = float(P["theta"]), 9 * math.sqrt(3) / 19 * float(P["s"])
    log10 = intervals.LOG10_2
    print(f"Version 0.1, disk of radius {intervals.R_DISK}: log10 leaves, envelope")
    for r, d in ((10, 30), (5, 15), (3, 7), (3, 9), (3, 12), (2, 6), (2, 8)):
        m, bits = intervals.hole_bits(theta, rho, r, d)
        print(f"  r={r:2} d={d:2}: {m:9,} sites, {bits * log10:9,.0f} ({bits / m:.2f} bits per site)", flush=True)
    for name, R, th, rh in (("Version 0.1", intervals.R_DISK, theta, rho),
                            ("L = 1000, Neumann slack with c = 1", 485, P["beta"] * Fraction(1004, 1000), 0.0)):
        intervals.R_DISK = R
        print(f"{name}, disk of radius {R}: log10 leaves, envelope and with a loss c per undecided hole")
        for r, d in SPACING.items():
            _, bits = intervals.hole_bits(float(th), rh, r, d)
            row = [f"envelope {bits * log10:,.0f}"]
            for c in sorted(set(LOSS_GRID) | {LOSSES[r]}, reverse=True):
                b = intervals.hole_bits(float(th), rh, r, d, "lossy", c)[1]
                row.append(f"c={c}{' (measured)' if c == LOSSES[r] else ''}: {b * log10:,.0f}")
            print(f"  r={r:2} d={d:2}: " + "; ".join(row), flush=True)
        B = intervals.margin(float(th), rh, math.pi * R * R, 2 * math.pi * R) / (4 * math.pi * float(th))
        print(f"  The margin of the disk is {B:,.0f} eigenvalues. A family is a single leaf below a loss per undecided hole of:")
        for r, d in SPACING.items():
            lo, hi = 0.0, 1.0
            for _ in range(20):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if intervals.hole_bits(float(th), rh, r, d, "lossy", mid)[1] * log10 < 1 else (lo, mid)
            print(f"  r={r:2} d={d:2}: {lo:.4f}, on {intervals.lattice_sites(R, d):,} sites", flush=True)
        if R == 3400:
            print("  Layers, r=3 d=9 at the measured loss: log10 leaves forced by the sets that remove a share f of the sites")
            print("  " + "  ".join(f"f={f}: {v:,.0f}" for f, v in layers(theta, rho, 3, 9, LOSSES[3])), flush=True)
    R = intervals.R_DISK = 3400
    B = intervals.margin(theta, rho, math.pi * R * R, 2 * math.pi * R) / (4 * math.pi * theta)
    print(f"Perimeter at most kappa times the disk's: present holes of radius r at most (kappa - 1) R / r.")
    print(f"Largest kappa for which the root leaf's shortfall stays below the margin {B:,.0f} of the disk:")
    for r in (1, 2, 3, 5, 10):
        none = (math.pi * r * r - rho * 2 * math.pi * r) / (4 * math.pi * theta)
        row = f"  r={r:2}: no credit, loss {none:.2f} per hole, kappa {1 + B * r / (R * none):.1f}"
        if r in LOSSES:
            row += f"; collective credit, loss {LOSSES[r]}, kappa {1 + B * r / (R * LOSSES[r]):.1f}"
        print(row)


def main(argv: list[str]) -> None:
    command = argv[1] if len(argv) > 1 else ""
    if command == "counts":
        counts()
        return
    args = [float(a) for a in argv[2:]]
    R, h, r, d, E = (args + [50.0, 0.25, 5.0, 15.0, 1.0][len(args):])[:5]
    extra = int(args[5]) if len(args) > 5 else 6
    commands = {"identity": identity, "certificate": lambda fam, _: certificate(fam), "worst": worst,
                "setwise": lambda fam, n: setwise(fam, min(n, 4)), "sharpen": lambda fam, n: sharpen(fam, 300),
                "variants": lambda fam, _: variants(fam), "fills": fills}
    if command not in commands:
        raise SystemExit(__doc__)
    commands[command](Family(R, h, r, d, E), extra)


if __name__ == "__main__":
    main(sys.argv)
