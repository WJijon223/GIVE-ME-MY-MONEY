from give_me_my_money.transactions import transactions
from give_me_my_money.calculations import (
    calculate_dues,
    redistribute_dues
)
from give_me_my_money.display import display_dues


def main():
    dues = calculate_dues(transactions)

    display_dues(dues, "DUES BEFORE")

    redistribute_dues(
        dues,
        person="Angie",
        payers=["William", "Chris", "Claudio"]
    )

    display_dues(dues, "DUES AFTER")


if __name__ == "__main__":
    main()