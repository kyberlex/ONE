# SIM-QA-29 RED-10: Re-Identification in Small Nodes (synthetic, uncalibrated)

**Constitution:** text of 2026-12-28, sha256 `1bc9296b5b31`; articles 4.3 `5e237951`, 7.4 `601dfdfe`. The run of 2026-11-16 recorded no version; these hashes were added on 2027-01-01.

`python3 sim_qa_29_reidentification.py --reps 400 --seed 20261116`

Share of a node's adults alone in their (age field, gender) cell, and in cells smaller than 5 and 10.
Two genders at 50/50: a lower bound on identification.

| Adults in node | Age field | Alone (identified) | Cell < 5 | Cell < 10 |
| ---: | :--- | ---: | ---: | ---: |
| 15 | YEAR | 89.8% | 100.0% | 100.0% |
| 15 | B5 | 57.5% | 99.7% | 100.0% |
| 15 | B10 | 34.5% | 97.8% | 100.0% |
| 15 | B3 | 7.6% | 75.2% | 100.0% |
| 30 | YEAR | 81.1% | 100.0% | 100.0% |
| 30 | B5 | 35.5% | 97.2% | 100.0% |
| 30 | B10 | 14.0% | 81.7% | 100.0% |
| 30 | B3 | 1.0% | 25.3% | 89.5% |
| 50 | YEAR | 69.3% | 99.9% | 100.0% |
| 50 | B5 | 18.3% | 87.9% | 100.0% |
| 50 | B10 | 4.8% | 50.2% | 97.9% |
| 50 | B3 | 0.1% | 5.8% | 45.6% |
| 100 | YEAR | 49.0% | 99.2% | 100.0% |
| 100 | B5 | 4.9% | 50.8% | 97.7% |
| 100 | B10 | 1.0% | 12.7% | 64.3% |
| 100 | B3 | 0.0% | 0.2% | 6.2% |
| 150 | YEAR | 34.7% | 97.0% | 100.0% |
| 150 | B5 | 2.0% | 24.2% | 85.7% |
| 150 | B10 | 0.4% | 5.2% | 27.9% |
| 150 | B3 | 0.0% | 0.0% | 0.6% |
| 300 | YEAR | 13.6% | 80.2% | 99.9% |
| 300 | B5 | 0.4% | 4.8% | 27.9% |
| 300 | B10 | 0.1% | 1.3% | 5.4% |
| 300 | B3 | 0.0% | 0.0% | 0.0% |
| 1000 | YEAR | 1.0% | 12.7% | 63.3% |
| 1000 | B5 | 0.0% | 0.4% | 1.9% |
| 1000 | B10 | 0.0% | 0.0% | 0.2% |
| 1000 | B3 | 0.0% | 0.0% | 0.0% |

YEAR = year of birth; B5 / B10 = five- / ten-year bands; B3 = 16-34, 35-64, 65+.
