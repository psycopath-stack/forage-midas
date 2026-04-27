from pathlib import Path
import json
import urllib.request

base = Path(r'd:\certificatio courses\jp morgan\forage-midas-flow\src\test\resources\test_data')
users = []
with open(base / 'lkjhgfdsa.hjkl', encoding='utf-8') as f:
    for line in f.read().strip().splitlines():
        name, bal = line.split(', ')
        users.append({'name': name, 'balance': float(bal)})

balances = [u['balance'] for u in users]
with open(base / 'alskdjfh.fhdjsk', encoding='utf-8') as f:
    for idx, line in enumerate(f.read().strip().splitlines(), start=1):
        s, r, a = line.split(', ')
        s_i, r_i = int(s) - 1, int(r) - 1
        amount = float(a)
        valid = 0 <= s_i < len(balances) and 0 <= r_i < len(balances) and balances[s_i] >= amount
        if not valid:
            print(f'{idx}: invalid or insufficient funds {s}->{r} {amount}')
            continue
        payload = json.dumps({'senderId': int(s), 'recipientId': int(r), 'amount': amount}).encode('utf-8')
        req = urllib.request.Request('http://localhost:8080/incentive', data=payload, headers={'Content-Type': 'application/json'})
        resp = json.loads(urllib.request.urlopen(req).read().decode())
        incentive = float(resp.get('amount', 0.0))
        print(f'{idx}: {s}->{r} {amount:.2f} incentive={incentive:.2f}')
        balances[s_i] -= amount
        balances[r_i] += amount + incentive

print('\nFinal balances:')
for i, u in enumerate(users, start=1):
    print(i, u['name'], f'{balances[i-1]:.2f}')
print('wilbur final:', balances[8])
print('rounded down:', int(balances[8]))
