# One Line of Python: Kadane's Algorithm

Entry for make.fun "Best One Line of Python" (u-mfnakmal-best-one-line-of-python-04eb5875).

One line of Python that runs Kadane's algorithm: the largest sum of any
contiguous subarray, in a single pass, using the walrus operator.

```python
print(max((lambda s=0:[(s:=max(x,s+x))for x in[-2,1,-3,4,-1,2,1,-5,4]])()))  # Kadane: max subarray sum
```

Running it prints `6`, the max subarray sum of `[-2, 1, -3, 4, -1, 2, 1, -5, 4]`
(the subarray `[4, -1, 2, 1]`).

## Run

```sh
python3 main.py
```

`main.py` writes the one-liner to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt` when that is set).

## License

MIT
