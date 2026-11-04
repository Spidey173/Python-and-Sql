"""
Infix to Prefix Conversion
============================
Difficulty: Medium

Convert an infix expression to prefix notation.

Approach: Reverse the expression, swap parentheses, apply modified
         infix-to-postfix, then reverse the result.
Time Complexity : O(n)
Space Complexity: O(n)
"""


def precedence(op):
    if op in ('+', '-'):
        return 1
    if op in ('*', '/'):
        return 2
    return 0


def infix_to_prefix(expression):
    stack = []
    result = []

    expression = expression[::-1]

    for ch in expression:
        if ch == '(':
            ch = ')'
        elif ch == ')':
            ch = '('

        if ch.isalnum():
            result.append(ch)
        elif ch == '(':
            stack.append(ch)
        elif ch == ')':
            while stack and stack[-1] != '(':
                result.append(stack.pop())
            stack.pop()
        else:
            while stack and stack[-1] != '(' and precedence(stack[-1]) > precedence(ch):
                result.append(stack.pop())
            stack.append(ch)

    while stack:
        result.append(stack.pop())

    return ''.join(result[::-1])
