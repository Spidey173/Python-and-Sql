"""
Evaluate Postfix Expression
============================
Difficulty: Medium

Evaluate a postfix (Reverse Polish Notation) expression.

Approach: Stack-based evaluation — push operands, pop for operators.
Time Complexity : O(n)
Space Complexity: O(n)
"""


def evaluate_postfix(expression):
    stack = []
    for ch in expression:
        if ch.isdigit():
            stack.append(int(ch))
        else:
            b = stack.pop()
            a = stack.pop()
            if ch == "+":
                stack.append(a + b)
            elif ch == "-":
                stack.append(a - b)
            elif ch == "*":
                stack.append(a * b)
            elif ch == "/":
                stack.append(a // b)
    return stack.pop()
