# Python ATM Simulator

A menu-driven console ATM written in Python 3 with no external libraries. It was built for Project Based Learning and the Python Project at Brainware University.

## Features
- PIN login with 3 attempts; the card is blocked after the third wrong PIN
- Withdraw money (balance check and a Rs. 20,000.00 total withdrawal limit)
- Deposit money
- Check balance
- Mini statement (last 5 transactions)
- Money transfer to a 10-digit account number
- Change PIN
- Exit with confirmation

Starting values: balance Rs. 10,000.00 and PIN `1234`. Data is kept in memory only and resets when the program restarts.

## Run the program
```
python atm_simulator.py
```
Use `python3` on Linux or macOS. Python 3.10 or later is recommended.

## Dashboard
![ATM simulator dashboard](docs/dashboard.png)

`dashboard/index.html` is a single-page dashboard that applies the same rules in the browser: a balance chart, withdrawal limit meter, mini statement and program output. Open the file in any browser, or enable GitHub Pages to host it. A sample session button replays five transactions that end at Rs. 8,250.25.

The dashboard rejects non-finite amounts such as "inf". The Python program accepts "inf" as a deposit amount, which is a known limitation.

## Testing
The program was checked with 23 functional test cases (all passed) and a five-step balance verification. See the project report for the full tables.
