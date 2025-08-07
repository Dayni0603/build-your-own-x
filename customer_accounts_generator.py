import json

# Paste your data here
account_ids = [
    "134200027783", "148300020299", "114300030468", "083000022473", "088100031002",
    "091200031068", "190200002083", "190200002083", "190200001728", "190200001749",
    "190200001749", "190200001982", "190200002012", "170200016079", "161600026171",
    "161600026171", "161600025948", "161600026733", "162400034420", "162400034336",
    # Add more account IDs as needed
]

branch_ids = [
    "1586", "1483", "0846", "0874", "0881", "0912", "1783", "1783", "1783", "1783",
    "1783", "1783", "1783", "1702", "1616", "1616", "1616", "1616", "1624", "1624",
    # Add more branch IDs as needed
]

# Combine into dictionary format
customer_accounts = [
    {"AccountId": aid, "BranchId": bid}
    for aid, bid in zip(account_ids, branch_ids)
]

# Final JSON structure
output = {"CustomerAccounts": customer_accounts}

# Save to file
with open("customer_accounts.json", "w") as f:
    json.dump(output, f, indent=2)

print("✅ File 'customer_accounts.json' has been created.")