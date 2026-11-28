"""Python keywords: words with a special meaning that cannot be used as variable names."""
import keyword

print("--- All Python keywords ---")
print(keyword.kwlist)
print("There are", len(keyword.kwlist), "keywords")

print("--- Is it a keyword? ---")
for word in ["if", "score", "class", "True", "true", "print"]:
    print(f"{word:<6} keyword: {keyword.iskeyword(word)}")
# Note: print is NOT a keyword. It is a built-in function,
# but you still should not use it as a variable name.

print("--- Keywords grouped by job ---")
groups = {
    "values": ["True", "False", "None"],
    "logic": ["and", "or", "not", "in", "is"],
    "selection": ["if", "elif", "else"],
    "loops": ["for", "while", "break", "continue"],
    "functions": ["def", "return", "lambda", "global"],
    "errors": ["try", "except", "finally", "raise"],
    "modules": ["import", "from", "as"],
}
for job, words in groups.items():
    print(f"{job:<10}", ", ".join(words))

# Trying to use a keyword as a variable name is a SyntaxError:
# class = "7B"      <- SyntaxError
class_name = "7B"   # a good alternative
print(class_name)
