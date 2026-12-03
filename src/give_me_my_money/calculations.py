from collections import defaultdict


def calculate_dues(transactions):
    dues = defaultdict(float)

    for amount, participants in transactions:
        share = amount / len(participants)

        for person in participants:
            dues[person] += share

    return dues


def redistribute_dues(dues, person, payers):
    share = dues[person] / len(payers)

    for payer in payers:
        dues[payer] += share

    dues[person] = 0