java = int(input(' enter marks '))
python = int(input(' enter marks '))
cpp = int(input(' enter marks '))

if not (0 <= java <= 100 and 0 <= python <= 100 and 0 <= cpp <= 100):
    print("invalid marks")
else:
    max_marks = 300
    totat_makrs = (java + python + cpp)
    percent = (totat_makrs / max_marks) * 100

    if (percent >= 75 and percent <= 100):
        print("Grade A ")
    elif (percent >= 50 and percent < 75):
        print("Grade B")
    elif (percent >= 30 and percent < 50):
        print("Grade C")
    else:
        print("Fail")
