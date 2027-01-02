#include <stdio.h>

#define MAX 100

int main(void) {
    int heights[MAX], stack[MAX];
    int n, top = -1, i;
    int height, width;
    long long maxArea = 0, area;

    printf("Enter number of bars: ");
    if (scanf("%d", &n) != 1 || n <= 0 || n > MAX) {
        printf("Invalid number of bars.\n");
        return 1;
    }

    printf("Enter bar heights: ");
    for (i = 0; i < n; i++) {
        if (scanf("%d", &heights[i]) != 1 || heights[i] < 0) {
            printf("Invalid bar height. Enter nonnegative integers.\n");
            return 1;
        }
    }

    for (i = 0; i <= n; i++) {
        int current = (i == n) ? 0 : heights[i];

        while (top != -1 && heights[stack[top]] > current) {
            height = heights[stack[top--]];
            width = (top == -1) ? i : i - stack[top] - 1;
            /* Widen before multiplication to handle large bar heights. */
            area = (long long)height * width;

            if (area > maxArea)
                maxArea = area;
        }

        if (i < n)
            stack[++top] = i;
    }

    printf("Largest rectangle area = %lld\n", maxArea);

    return 0;
}
