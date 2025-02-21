# Airline check-in system

[![tests](https://github.com/afnanamirruddin/python-airline-check-in-system/actions/workflows/tests.yml/badge.svg)](https://github.com/afnanamirruddin/python-airline-check-in-system/actions/workflows/tests.yml)
[![Open airline_check_in_system.ipynb in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/afnanamirruddin/python-airline-check-in-system/blob/main/airline_check_in_system.ipynb)

A file-handling program for an airline gate. Passenger records live in a plain text file. The program reads them, appends a new passenger, updates one passenger's status to *Checked In*, rewrites the file, and finishes with a count of checked-in and pending passengers.

## Data file

`passengers.txt`, one record per line:

```text
Adam,12A,Pending
Sarah,12B,Checked In
Daniel,13A,Pending
Aina,13B,Pending
Kevin,14A,Checked In
```

Running the notebook changes this file. Restore it with `git checkout passengers.txt`.

## Sample run

```text
===== SKYLINK AIRLINES CHECK-IN SYSTEM =====

---------- CURRENT PASSENGERS ----------

['Adam', '12A', 'Pending']
['Sarah', '12B', 'Checked In']
['Daniel', '13A', 'Pending']
['Aina', '13B', 'Pending']
['Kevin', '14A', 'Checked In']

---------- ADD NEW PASSENGER ----------

Enter passenger name : Michael
Enter seat number    : 14B

New passenger added successfully!

---------- UPDATE CHECK-IN STATUS ----------

Enter passenger name : Daniel

Check-in successful for Daniel!

---------- UPDATED PASSENGERS ----------

['Adam', '12A', 'Pending']
['Sarah', '12B', 'Checked In']
['Daniel', '13A', 'Checked In']
['Aina', '13B', 'Pending']
['Kevin', '14A', 'Checked In']
['Michael', '14B', 'Pending']

---------- CHECK-IN SUMMARY ----------

Checked In : 3
Pending    : 3

=========== END OF PROGRAM ===========
```

## Design

| Step | File mode | What happens |
|---|---|---|
| 1. show passengers | `r` | each line split into a list and printed |
| 2. add passenger | `a` | `name,seat,Pending` appended |
| 3. check in | `r`, then `w` | all records read, one status changed, file rewritten |
| 4. show updated | `r` | lists printed again |
| 5. summary | | count of *Checked In* and *Pending* |

## Test cases

All tests run on a copy of the file in a temporary folder, so the shipped file is never changed.

| ID | Input | Expected |
|---|---|---|
| AC-01 | add Michael 14B, check in Daniel | Daniel *Checked In*; Checked In 3, Pending 3 |
| AC-02 | same | file now holds 6 records, Michael *Pending* |
| AC-03 | check in a name not in the file | *not found* message; Checked In 2, Pending 4 |
| AC-04 | add Zara, then check in Zara | the new passenger can be checked in straight away |
| AC-05 | name in a different case (`daniel`) | not found: names are matched exactly |

## Limitations

- Names are matched exactly, including case.
- A name or seat containing a comma would break the record format.
- If two passengers share a name, only the first is checked in.

## Run it

**In the browser:** click the Colab badge above, then run the code cell and answer the prompts.

**On your computer** (Python 3.8 or later):

```bash
pip install notebook
jupyter notebook airline_check_in_system.ipynb
```

Open `airline_check_in_system.ipynb`, run the code cell and type your answers when asked.

`passengers.txt` must sit in the same folder as the notebook. In Colab, upload it with the Files panel first.

## Tests

The tests run each notebook's code with scripted keyboard input and check what it prints.

```bash
pip install -r requirements-dev.txt
pytest -q
```

GitHub Actions runs the same tests on every push.

## License

© Afnan Amirruddin. All rights reserved. Shared for viewing and learning.
