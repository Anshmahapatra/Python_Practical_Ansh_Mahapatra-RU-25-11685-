# Name: Ansh Mahapatra
# Roll Number: RU-25-11685
# Unit: 1
# Question Number: 1.2

# Text Forensics & Password Policy Auditor

text = input("Enter a paragraph: ")
password = input("Enter a candidate password: ")
email = input("Enter an email (for masking): ").strip()
phone = input("Enter a phone number (for masking): ").strip()

# ---- word / sentence count ----
words = [w.strip(".,!?;:\"'()") for w in text.split()]
words = [w for w in words if w]
sentences = text.count(".") + text.count("!") + text.count("?")

# ---- character breakdown ----
upper = lower = digits = special = spaces = 0
for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

# ---- palindrome & reversed words ----
palindromes = sorted({w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]})
reversed_words = " ".join(w[::-1] for w in words)

# ---- masking ----
if "@" in email:
    name, domain = email.split("@", 1)
    if len(name) > 2:
        masked_email = name[0] + "*" * (len(name) - 2) + name[-1] + "@" + domain
    else:
        masked_email = "*" * len(name) + "@" + domain
else:
    masked_email = "Invalid email"
masked_phone = "*" * (len(phone) - 4) + phone[-4:] if len(phone) > 4 else "Invalid phone"

print("\n========== TEXT FORENSICS REPORT ==========")
print("Word count        :", len(words))
print("Sentence count    :", sentences)
print("Uppercase letters :", upper)
print("Lowercase letters :", lower)
print("Digits            :", digits)
print("Special symbols   :", special)
print("Spaces            :", spaces)
print("Palindrome words  :", palindromes if palindromes else "None")
print("Reversed words    :", reversed_words)
print("Masked email      :", masked_email)
print("Masked phone      :", masked_phone)

# ---- password audit (5 rules) ----
rules = {
    "Length >= 10": len(password) >= 10,
    "Has upper & lower case": any(c.isupper() for c in password) and any(c.islower() for c in password),
    "Has a digit": any(c.isdigit() for c in password),
    "Has a symbol": any((not c.isalnum()) and (not c.isspace()) for c in password),
    "No spaces": " " not in password,
}
score = 0
print("\n========== PASSWORD AUDIT ==========")
for rule, ok in rules.items():
    print(("[PASS] " if ok else "[FAIL] ") + rule)
    if ok:
        score += 1
label = "Very Weak" if score <= 1 else "Weak" if score == 2 else "Medium" if score == 3 else "Strong" if score == 4 else "Very Strong"
print("Strength score:", str(score) + "/5 ->", label)
