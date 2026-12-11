# Bandwidth Allocator

A small Python project that distributes a fixed Internet bandwidth capacity among users according to priority weights and each user's requested maximum bandwidth.

## Requirements
- Python 3.9 or newer
- No third-party packages are required to run the allocator or tests.
- `matplotlib` is optional and is only needed to regenerate the chart.

## Run (Windows 11)
1. Install Python 3 from https://www.python.org/downloads/ and enable **Add Python to PATH**.
2. Extract the ZIP file.
3. Open the extracted `Bandwidth_Allocator` folder.
4. Open Command Prompt in that folder (File Explorer address bar: type `cmd` and press Enter).
5. Run:
   ```bash
   python src/allocator.py
   ```
6. Enter the total available Mbps, number of users, then each user's name, requested Mbps, and positive priority.

## Run tests
```bash
python -m unittest discover -s tests -v
```

## Allocation policy
Priority is treated as a positive weight, not as a rank. If available bandwidth is insufficient, users below their requested caps share the remaining capacity in proportion to their priority weights. If a user reaches their requested cap, the unused portion is redistributed among the remaining users. A user's allocation never exceeds their requested bandwidth, and total allocation never exceeds total capacity.

## Project structure
- `src/allocator.py`: allocation algorithm and interactive command-line program.
- `tests/test_allocator.py`: automated unit tests.
- `data/sample_users.csv`: sample input data.
- `results/sample_results.csv`: results for the documented sample scenario.
- `results/allocation_chart.png`: chart for the same sample scenario.
- `docs/REPORT.md`: concise academic report.
