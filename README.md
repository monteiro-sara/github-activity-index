# Contribution–Activity Index (CAI)

A transparent metric for jointly describing contribution volume and active days on GitHub.

![Contribution–Activity metric field](assets/cai-field.svg)

## Proposed metrics

Let $T$ be the number of observed calendar days, $c_t$ the contribution count on day $t$, $C=\sum_{t=1}^{T}c_t$ and $D=\sum_{t=1}^{T}\mathbf{1}(c_t>0)$.

| Metric | Equation | Interpretation |
|---|---|---|
| Volume | $C$ | Total contributions |
| Coverage | $D/T$ | Fraction of days active |
| Intensity | $C/D$ | Contributions per active day (undefined if inactive) |
| Calendar rate | $C/T$ | Contributions per observed day |
| Contribution–Activity Index | $\mathrm{CAI}=\sqrt{CD}$ | Joint volume and activity breadth |
| Time-normalized CAI | $\mathrm{nCAI}=\sqrt{CD}/T$ | Joint activity per observed day |

The normalized index is equivalently $\sqrt{(C/T)(D/T)}$. It is not bounded by one and is not a percentile or a measure of software quality. For equal observation periods, both indices yield identical rankings.

## Worked example

The same 1,000 contributions can produce different CAI values:

| Contributions | Active days | Observation days | CAI | nCAI |
|---:|---:|---:|---:|---:|
| 1000 | 10 | 365 | 100.00 | 0.274 |
| 1000 | 50 | 365 | 223.61 | 0.613 |
| 1000 | 100 | 365 | 316.23 | 0.866 |
| 1000 | 250 | 365 | 500.00 | 1.370 |

The original illustrative example (1,542 contributions, 73 active days) gives CAI ≈ 335.51.

## Interactive metric field

Open [the interactive calculator](https://monteiro-sara.github.io/github-activity-index/) if GitHub Pages is enabled, or open `index.html` locally. Adjust contribution volume, active days and observation window independently.

## Python usage

No dependencies; Python 3.10+.

```sh
python cai.py --contributions 1542 --active-days 73 --days 339
python cai.py --csv examples/daily.csv
python -m unittest discover -s tests
```

The CSV format requires consecutive UTC calendar dates and nonnegative integer counts including explicit zero-activity days. Missing dates are rejected, not assumed to be zeros. Select consistent contribution types and visibility rules before comparing accounts or repositories.

## Scope and limitations

CAI rewards activity breadth, not chronological spacing: two distributions with the same C and D have identical scores. It does not distinguish contribution types, assess code quality, identify automation, or infer productivity. Compare matched definitions and complete observation periods; GitHub visibility and attribution rules affect counts. This is a proposed descriptive index, not a validated performance score.

## Citation

Monteiro S. Contribution–Activity Index (CAI). Proposed open-source methodology, 2026. See [CITATION.cff](CITATION.cff).

MIT license.

