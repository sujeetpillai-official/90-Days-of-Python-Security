# List of servers and their current patch status (True = Patched, False = Vulnerable)

servers = [
    ("Web-Srv-01", True),
    ("DB-Srv-01", False),
    ("Mail-Srv-01", True),
    ("App-Srv-01", False),
]

print("--- GRC AUDIT REPORT ---")

# The Loop: Iterating through each server to find risks
for name, status in servers:
    if status == True:
        print(f"[OK] {name} is compliant with patching policy.")
    else:
        print(f"[!] ALERT: {name} is NON-COMPLIANT. Action required.")

vulnerabilities = 8
critical_threats = 2

#  math right inside the string!
print(f"Report: Found {vulnerabilities + critical_threats} total issues.")

print("--- END OF REPORT ---")
print(
    f"Program created by Sujeet Pillai: {vulnerabilities + critical_threats}: checked"
)
