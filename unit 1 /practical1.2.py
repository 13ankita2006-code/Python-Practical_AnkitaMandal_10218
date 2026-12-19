
# Name: Ankita Mandal
# Roll No: 10218
# Unit: 1
# Question: 1.2
# Program: Text Forensics & Password Policy Auditor

print("===== TEXT FORENSICS & PASSWORD POLICY AUDITOR =====")

# Accept a multi-word paragraph
paragraph = input("\nEnter a multi-word paragraph: ")

# Accept candidate password
password = input("Enter a candidate password: ")

# Word and sentence count
words = paragraph.split()
word_count = len(words)

sentences = paragraph.replace("!", ".").replace("?", ".").split(".")
sentence_count = len([s for s in sentences if s.strip()])

# Character breakdown
uppercase = 0
lowercase = 0
digits = 0
special_symbols = 0
spaces = 0

for ch in paragraph:
    if ch.isupper():
        uppercase += 1
    elif ch.islower():
        lowercase += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special_symbols += 1

# Palindrome words
palindrome_words = []

for word in words:
    clean_word = word.strip(".,!?;:").lower()

    if len(clean_word) > 1 and clean_word == clean_word[::-1]:
        palindrome_words.append(clean_word)

# Reversed words
reversed_words = []

for word in words:
    reversed_words.append(word[::-1])

# Masked preview
masked_preview = paragraph

# Email masking
if "@" in paragraph:
    email_parts = paragraph.split()

    for item in email_parts:
        if "@" in item:
            email = item.strip(".,!?")
            parts = email.split("@")

            if len(parts) == 2:
                username = parts[0]
                domain = parts[1]

                if len(username) > 2:
                    masked_email = username[:2] + "*" * (len(username) - 2)
                else:
                    masked_email = "*" * len(username)

                masked_preview = masked_preview.replace(
                    email, masked_email + "@" + domain
                )

# Phone masking
for item in paragraph.split():
    phone = item.strip(".,!?")

    if phone.isdigit() and len(phone) >= 10:
        masked_phone = "*" * (len(phone) - 4) + phone[-4:]
        masked_preview = masked_preview.replace(phone, masked_phone)

# Password security rules
rules = []

rules.append(len(password) >= 10)
rules.append(any(ch.isupper() for ch in password)
             and any(ch.islower() for ch in password))
rules.append(any(ch.isdigit() for ch in password))
rules.append(any(not ch.isalnum() and not ch.isspace()
                 for ch in password))
rules.append(not any(ch.isspace() for ch in password))

strength_score = sum(rules)

# Display report
print("\n===== TEXT FORENSICS REPORT =====")

print("Word Count:", word_count)
print("Sentence Count:", sentence_count)

print("\nCharacter Breakdown:")
print("Uppercase Letters:", uppercase)
print("Lowercase Letters:", lowercase)
print("Digits:", digits)
print("Special Symbols:", special_symbols)
print("Spaces:", spaces)

print("\nPalindrome Words:", palindrome_words)
print("Reversed Words:", reversed_words)

print("\nMasked Preview:")
print(masked_preview)

print("\n===== PASSWORD SECURITY REPORT =====")

security_rules = [
    "Length >= 10",
    "Mixed Uppercase and Lowercase",
    "Contains Digit",
    "Contains Special Symbol",
    "No Spaces"
]

for i in range(5):
    status = "PASS" if rules[i] else "FAIL"
    print(security_rules[i], ":", status)

print("\nPassword Strength Score:", strength_score, "/ 5")

if strength_score == 5:
    print("Password Strength: STRONG")
elif strength_score >= 3:
    print("Password Strength: MODERATE")
else:
    print("Password Strength: WEAK")
