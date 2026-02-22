def generate_report(users):
    print("\n--- Validation Report ---")
    print(f"Total valid users: {len(users)}")

    domains = {}
    for user in users:
        domain = user["email"].split("@")[1]
        domains[domain] = domains.get(domain, 0) + 1

    print("\nEmail Domain Distribution:")
    for domain, count in domains.items():
        print(f"{domain}: {count}")