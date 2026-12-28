
# Check whether the given parentheses are valid
def is_valid(s):
    stack = []

    # Dictionary stores the expected closing bracket for each opening bracket
    pairs = {
        '(': ')',
        '{': '}',
        '[': ']'
    }

    # Traverse each character in the input string
    for i in s:

        # If the character is an opening bracket,
        # push its expected closing bracket onto the stack
        if i in pairs:
            stack.append(pairs[i])

        # If the stack is empty, there is no opening bracket to match
        # Otherwise, pop the expected closing bracket and compare it
        # with the current closing bracket
        elif not stack or stack.pop() != i:
            return False

    # If the stack is empty, all brackets have been matched
    # Otherwise, some opening brackets are still unmatched
    return not stack


# Test cases
print(is_valid("()"))       # True
print(is_valid("()[]{}"))   # True
print(is_valid("(]"))       # False
print(is_valid("([)]"))     # False
print(is_valid("{[]}"))     # True
