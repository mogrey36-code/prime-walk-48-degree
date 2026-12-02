# The 48° Prime Walk

**Mohamed Greyssa — Canton, Ohio — December 2, 2026**

Walk the counting numbers one step at a time, turning at every prime — left at the first prime, right at the next, left, right, and so on. Draw a straight line from the start to each prime. Every one of those lines points in nearly the same direction, and none of them, in checks up to 100,000,000, rises above **48.18°** — an angle set very early, by the prime 37. Over the long run the direction settles toward exactly 45°.

This is a **conjecture with computational evidence, not a proof**. The open problem is showing that no prime, however large, can ever cross the line set by 37. Try to break it.

## The walk

1. Start at the number 1, at position (0, 0), facing right (east).
2. Step forward one position for each next number: 2, 3, 4, and so on.
3. Whenever the number landed on is prime, turn 90°. Alternate the turns: left at the first prime, right at the second, left at the third, and so on.
4. The walk climbs as a staircase to the upper right: it only ever moves east or north.

## The conjecture — the 48-degree ceiling

For every prime *p*, the angle of the line from the start of the walk to *p*, measured from the horizontal, is at most **48.18°**. The bound is reached by *p* = 37, which sits at (17, 19), and by no later prime in any range checked.

## The angle settles at 45°

For a prime at position (x, y), with up steps and right steps adding to N − 1:

```
angle(N) = arctan(up ÷ right)
```

As N grows, the steps up and the steps right even out toward half the total each, so up ÷ right approaches 1 and arctan(1) = 45°. Measured: 45.1° near ten million, 45.01° near one hundred million.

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
