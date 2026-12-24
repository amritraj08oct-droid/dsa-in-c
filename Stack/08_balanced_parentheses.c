#include <stdio.h>
#include <string.h>

#define MAX 100

char stack[MAX];
int top = -1;

void push(char ch) {
    if (top < MAX - 1)
        stack[++top] = ch;
}

char pop(void) {
    return stack[top--];
}

int isMatchingPair(char open, char close) {
    return (open == '(' && close == ')') ||
           (open == '[' && close == ']') ||
           (open == '{' && close == '}');
}

int main(void) {
    char expression[MAX];
    int i, balanced = 1;

    printf("Enter an expression: ");
    if (fgets(expression, MAX, stdin) == NULL) {
        printf("No expression provided.\n");
        return 0;
    }

    /* Reject a truncated line instead of checking only its prefix.
       An expression of exactly MAX - 1 characters is allowed. */
    if (strchr(expression, '\n') == NULL) {
        int next = getchar();
        if (next != '\n' && next != EOF) {
            printf("Expression is too long (maximum %d characters).\n", MAX - 1);
            return 0;
        }
    }

    for (i = 0; expression[i] != '\0' && expression[i] != '\n'; i++) {
        if (expression[i] == '(' || expression[i] == '[' || expression[i] == '{') {
            push(expression[i]);
        } else if (expression[i] == ')' || expression[i] == ']' || expression[i] == '}') {
            if (top == -1 || !isMatchingPair(pop(), expression[i])) {
                balanced = 0;
                break;
            }
        }
    }

    if (top != -1)
        balanced = 0;

    if (balanced)
        printf("Parentheses are balanced.\n");
    else
        printf("Parentheses are not balanced.\n");

    return 0;
}
