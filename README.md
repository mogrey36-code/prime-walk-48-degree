# The 48° Prime Walk

**Mohamed Greyssa — Canton, Ohio — December 2, 2026**

**Published on Zenodo:** https://doi.org/10.5281/zenodo.24744825 (Version v1, December 2, 2026)

Walk the counting numbers one step at a time, turning at every prime — left at the first prime, right at the next, left, right, and so on. Draw a straight line from the start to each prime. Every one of those lines points in nearly the same direction, and none of them, in checks up to 100,000,000, rises above **48.18°** — an angle set very early, by the prime 37. Over the long run the direction settles toward exactly 45°.

This is a **conjecture with computational evidence, not a proof**. The open problem is showing that no prime, however large, can ever cross the line set by 37. Try to break it.

## The walk

1. Start at the number 1, at position (0, 0), facing right (east).
2. Step forward one position for each next number: 2, 3, 4, and so on.
3. Whenever the number landed on is prime, turn 90°. Alternate the turns: left at the first prime, right at the second, left at the third, and so on.
4. The walk climbs as a staircase to the upper right: it only ever moves east or north.

## The Greyssa function

Let π(n) be the number of primes ≤ n. For N ≥ 2, count the steps by the direction they go:

```
U(N) = #{ m : 2 ≤ m ≤ N, π(m−1) is odd }    (steps up)
R(N) = #{ m : 2 ≤ m ≤ N, π(m−1) is even }   (steps right)
U(N) + R(N) = N − 1
```

The step landing on m goes up exactly when the count of primes before m is odd — because the heading flips at every prime, starting east. The Greyssa function is the angle of the walk at N:

```
G(N) = arctan( U(N) ÷ R(N) )
```

Both claims in this note are statements about G: the ceiling says G(p) ≤ arctan(19/17) ≈ 48.18° at every prime p (equality at p = 37), and the limit says G(N) → 45° as N → ∞.

## The conjecture — the 48-degree ceiling

For every prime *p*, the angle of the line from the start of the walk to *p*, measured from the horizontal, is at most **48.18°**. The bound is reached by *p* = 37, which sits at (17, 19), and by no later prime in any range checked.

## The angle settles at 45°

For a prime at position (x, y), with up steps and right steps adding to N − 1:

```
angle(N) = arctan(up ÷ right)
```

As N grows, the steps up and the steps right even out toward half the total each, so up ÷ right approaches 1 and arctan(1) = 45°. Measured: 45.1° near ten million, 45.01° near one hundred million, 45.002° near ten billion.

## Second conjecture — the 45° limit

**angle(N) → 45° as N → ∞.** The limit holds exactly when the walk spends half its steps going up and half going right — which is the same as the prime-counting function π(n) being even about half the time. That even-out is itself unproven: the prime number theorem says nothing about it, and the best known result only shows each parity occurs a positive fraction of the time. So the 45° limit is a second open problem contained in this walk.

| Walked to | Walk angle |
|---:|---:|
| 10,000,000 | 45.10° |
| 100,000,000 | 45.009° |
| 10,000,000,000 | 45.002° |

## The conjecture in its cleanest form

Write s(n) = (−1)^π(n): a +1/−1 sign that flips every time n passes a prime. The imbalance is minus the sum of those signs:

```
D(N) = U(N) − R(N) = − Σ_{n=1}^{N−1} s(n)
```

So the 45° limit is exactly the statement that the average of this prime-driven sign sequence tends to zero:

```
lim_{N→∞} (1/(N−1)) Σ_{n=1}^{N−1} (−1)^π(n) = 0
```

Measured, the average is −0.00169 at ten million, −0.00016 at a hundred million, −0.000035 at ten billion, −0.0000045 at a trillion — shrinking toward zero from below, unproven.

## What was checked

| Walked to | Primes | Steepest line | Set by |
|---|---:|---:|---:|
| 1,001 | 168 | 48.18° | 37 |
| 10,001 | 1,229 | 48.18° | 37 |
| 100,001 | 9,592 | 48.18° | 37 |
| 100,000,000 | 5,761,455 | 48.18° | 37 |

Breaking the ceiling would take a prime gap far larger than primes ever produce: a gap of 54,601 numbers would be needed near 1,000,000, and 570,296 near 10,000,000. The largest real prime gap up to 100,000,000 is only 220.

## Try to break it

Run the check yourself:

```
python3 check_ceiling.py           # checks to 100,000,001 (about 20 seconds)
python3 check_ceiling.py 1000001   # quicker check to one million
```

## Files

- `the-48-degree-prime-walk.pdf` — the one-page write-up.
- `check_ceiling.py` — the verification script.

## Status

The general idea of turning at primes is old — compare the Ulam spiral of 1963 — but this alternating left-right walk, its prime lines, and the 48.18° ceiling are stated here as a new observation. The proof is the open problem.
