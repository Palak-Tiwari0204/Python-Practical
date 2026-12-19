# Name     : <Your Name>
# Roll No  : <Your Roll No>
# Unit     : 1
# Question : 1.2

"""1.2 Text Forensics & Password Policy Auditor"""


def mask_word(word):
    """Mask a word if it looks like an email address or a phone number."""
    core = word.rstrip(".,;:!?")
    tail = word[len(core):]

    if core.count("@") == 1:
        name, domain = core.split("@")
        if name and "." in domain:
            return name[0] + "*" * (len(name) - 1) + "@" + domain + tail

    number = core.replace("-", "")
    if number.startswith("+"):
        number = number[1:]
    if number.isdigit() and 10 <= len(number) <= 13:
        return "*" * (len(core) - 4) + core[-4:] + tail

    return word


paragraph = input("Enter a paragraph: ").strip()
while len(paragraph.split()) < 2:
    paragraph = input("Please enter at least two words: ").strip()

password = input("Enter a candidate password: ")

# ---------- Word and sentence count ----------
words = paragraph.split()

sentences = 0
for word in words:
    # A sentence ends where a word ends with . ! or ?
    if word.rstrip("\"')").endswith((".", "!", "?")):
        sentences += 1
if not words[-1].rstrip("\"')").endswith((".", "!", "?")):
    sentences += 1                      # last sentence has no punctuation

# ---------- Character breakdown ----------
upper = lower = digit = space = special = 0
for ch in paragraph:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digit += 1
    elif ch.isspace():
        space += 1
    else:
        special += 1                    # includes letters that have no case

# ---------- Palindromes and reversed words ----------
palindromes = []
reversed_words = []
for word in words:
    clean = ""
    for ch in word:
        if ch.isalnum():
            clean += ch
    if len(clean) > 1 and clean.lower() == clean.lower()[::-1]:
        palindromes.append(clean)
    reversed_words.append(word[::-1])

masked = " ".join(mask_word(w) for w in words)

# ---------- Report ----------
print("\n========== TEXT REPORT ==========")
print("Word count        :", len(words))
print("Sentence count    :", sentences)
print("Uppercase letters :", upper)
print("Lowercase letters :", lower)
print("Digits            :", digit)
print("Special symbols   :", special)
print("Spaces            :", space)
print("Palindrome words  :", ", ".join(palindromes) if palindromes else "None")
print("Reversed words    :", " ".join(reversed_words))
print("Masked preview    :", masked)

# ---------- Password audit ----------
rules = {
    "Length >= 10": len(password) >= 10,
    "Mixed case": any(c.isupper() for c in password)
                  and any(c.islower() for c in password),
    "Contains a digit": any(c.isdigit() for c in password),
    "Contains a symbol": any(not c.isalnum() and not c.isspace()
                             for c in password),
    "No spaces": password != "" and not any(c.isspace() for c in password),
}

print("\n======= PASSWORD AUDIT =======")
score = 0
for rule, passed in rules.items():
    print(f"{rule:<20}: {'PASS' if passed else 'FAIL'}")
    score += int(passed)                # type casting: bool -> int

print(f"Strength score      : {score}/5")
if score == 5:
    print("Verdict             : Strong")
elif score >= 3:
    print("Verdict             : Moderate")
else:
    print("Verdict             : Weak")
