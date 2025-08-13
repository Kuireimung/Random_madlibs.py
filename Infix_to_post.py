def is_operator(c):
    return c in {'+', '-', '*', '/', '^'}

def precedence(c):
    if c == '+' or c == '-':
        return 1
    elif c == '*' or c == '/':
        return 2
    elif c == '^':
        return 3
    return -1

def infix_to_prefix(expression):
    # Reverse the infix expression
    expression = expression[::-1]  # Reverse the entire string
    
    # Reverse parentheses - '(' becomes ')', and ')' becomes '('
    expression = ''.join(['(' if char == ')' else ')' if char == '(' else char for char in expression])
    
    stack = []
    prefix = []
    
    for char in expression:
        if char.isalnum():  # If the character is an operand, append it to the result
            prefix.append(char)
            
        elif char == '(':  # If the character is '(', push it to the stack
            stack.append(char)
        
        elif char == ')':  # If the character is ')', pop until '(' is encountered
            while stack and stack[-1] != '(':
                prefix.append(stack.pop())
            stack.pop()  # Remove '('
        
        else:  # If the character is an operator
            while stack and precedence(stack[-1]) > precedence(char):
                prefix.append(stack.pop())
            stack.append(char)
    
    # Pop all remaining operators in the stack
    while stack:
        prefix.append(stack.pop())
    
    # Reverse the prefix list to get the final prefix expression
    return ''.join(prefix[::-1])

# Test cases
infix_expression1 = "A * B + C / D"
infix_expression2 = "(A - B / C) * (A / K - L)"

# Convert the infix expressions to prefix
prefix1 = infix_to_prefix(infix_expression1)
prefix2 = infix_to_prefix(infix_expression2)

# Output results
print("Infix:", infix_expression1)
print("Prefix:", prefix1)

print("Infix:", infix_expression2)
print("Prefix:", prefix2)
