import sys

question = "   "
if len(sys.argv) > 1:
    question = sys.argv[1]

key = question.strip()
if key == "":
    print("Please enter a question.")
elif len(key) > 500:
    print("Please enter a question of 500 characters or fewer.")
else:
    print("Ready to search")
