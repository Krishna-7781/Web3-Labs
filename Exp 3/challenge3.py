from chain import *

def validate_with_balances(chain):
    bal = {}
    for i, b in enumerate(chain):
        if b["hash"] != block_hash(b):
            return f"Block {i} INVALID: contents do not match hash"
        if not b["hash"].startswith("0" * DIFFICULTY):
            return f"Block {i} INVALID: no proof of work"
        if i > 0 and b["prev_hash"] != chain[i-1]["hash"]:
            return f"Block {i} INVALID: broken link to block {i-1}"
        for t in b["transactions"]:
            sender, receiver, amount = t["from"], t["to"], t["amount"]
            if sender != "SYSTEM":
                if bal.get(sender, 0) < amount:
                    return f"Block {i} INVALID: {sender} has insufficient funds ({bal.get(sender, 0)} < {amount})"
                bal[sender] -= amount
            bal[receiver] = bal.get(receiver, 0) + amount
    return "Chain is VALID"

# Test 1: valid default chain
print("Original chain:", validate_with_balances(chain))

# Test 2: tampered chain where Asha tries to spend 500 with only 100 available
tampered = [mine(0, [tx("SYSTEM", "Asha", 100)], "0" * 64)]
tampered.append(mine(1, [tx("Asha", "Ravi", 500)], tampered[-1]["hash"]))
print("Tampered chain:", validate_with_balances(tampered))