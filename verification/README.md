# Reproduce the finite checks

Use Python 3.11 or later from the repository root. The script uses the standard library.

~~~sh
python3 verification/check.py
python3 verification/check_window.py
~~~

The [fixed-window check](check_window.py) brackets the golden ratio by rationals and checks all 121393 prefix steps, including the post-step times for inverse letters. It counts allowed crossing terms at clipped ends on chains through 12 sites. Geometric tail bounds and the short-response remainder give a coefficient below 1/16 (about 0.017024). This checks the constants in the [window comparison](../science/window.md). The shell identity and the reduction to one-site outputs require the argument there.

The [executable checks](check.py) test finite cases. The [proof](../science/proof.md) supplies the general argument. See the [overview](../README.md) for the physical scope.
