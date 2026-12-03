def display_dues(dues, title):
    print(f"\n======= {title} =======")

    for person, amount in sorted(dues.items()):
        print(f"{person}: ${amount:.2f}")