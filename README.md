# GIVE ME MY MONEY 💸

### The Halloween Debt Collection Agency

A Python-powered expense-splitting application built to calculate exactly how much my family owes me from Halloweekend.

Because apparently, being the family ATM is a thankless job.

## Features

- **Expense Splitting:** Automatically divides shared expenses among participants.
- **Debt Redistribution:** Reassigns one person's outstanding balance to designated people.
- **Balance Tracking:** Calculates everyone's total amount owed.
- **Financial Accountability:** No more "I'll pay you back later."

## Tech Stack

- Python 3.12+
- uv (dependency and environment management)
- pytest (testing)

## Getting Started

### Prerequisites

- Python 3.12 or newer
- [uv](https://docs.astral.sh/uv/getting-started/installation/)

### Installation

1. Clone the repository:

   ```bash
   git clone <YOUR_REPOSITORY_URL>
   cd GIVE-ME-MY-MONEY
   ```

2. Set up the virtual environment and install dependencies:

   ```bash
   uv sync
   ```

3. Run the application:

   ```bash
   uv run give-me-my-money
   ```

### Running Tests

Execute the test suite using:

```bash
uv run pytest
```

## Usage

1. Add expenses and participants to `transactions.py`.
2. Configure any debt redistribution rules in `main.py`.
3. Run the application.
4. Review everyone's outstanding balance.
5. Collect your money.

## Mission Statement

We don't forget. We don't forgive. We collect.

**Halloween was October 31st. The deadline to pay was November 1st.**
