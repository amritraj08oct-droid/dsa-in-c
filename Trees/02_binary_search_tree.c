#include <stdio.h>
#include <stdlib.h>
#include <limits.h>
#include <errno.h>
#include <ctype.h>
#include <string.h>

typedef struct Node {
    int data;
    struct Node *left, *right;
} Node;

/* BST: smaller keys go left; larger keys go right.
   Duplicate keys are ignored. Inorder traversal prints sorted keys.

   Built-in keys: 50, 30, 70, 20, 40, 60, 80, 30
   Example input: 40
   Expected output: 40 found in BST.

   Insertion and search take O(h) time (h = tree height).
   Insertion uses O(h) recursion space; iterative search uses O(1).
   Inorder traversal and cleanup take O(n) time and O(h) stack space. */
int insert(Node **root, int key) {
    if (*root == NULL) {
        Node *node = malloc(sizeof *node);
        if (node == NULL) return 0;

        node->data = key;
        node->left = node->right = NULL;
        *root = node;
    } else if (key < (*root)->data) {
        return insert(&(*root)->left, key);
    } else if (key > (*root)->data) {
        return insert(&(*root)->right, key);
    }
    return 1;
}

int search(const Node *root, int key) {
    while (root != NULL) {
        if (key == root->data) return 1;
        root = key < root->data ? root->left : root->right;
    }
    return 0;
}

void inorder(const Node *root) {
    if (root == NULL) return;
    inorder(root->left);
    printf(" %d", root->data);
    inorder(root->right);
}

void freeTree(Node *root) {
    if (root == NULL) return;
    freeTree(root->left);
    freeTree(root->right);
    free(root);
}

/* Read a complete integer, rejecting malformed and out-of-range input. */
int readKey(int *key) {
    char line[64], *end;
    if (fgets(line, sizeof line, stdin) == NULL) return 0;
    if (strchr(line, '\n') == NULL && !feof(stdin)) return 0;

    errno = 0;
    long value = strtol(line, &end, 10);
    if (end == line || errno == ERANGE || value < INT_MIN || value > INT_MAX)
        return 0;
    while (isspace((unsigned char)*end)) end++;
    if (*end != '\0') return 0;

    *key = (int)value;
    return 1;
}

int main(void) {
    Node *root = NULL;
    int keys[] = {50, 30, 70, 20, 40, 60, 80, 30};
    int n = sizeof keys / sizeof keys[0];
    int key;

    for (int i = 0; i < n; i++) {
        if (!insert(&root, keys[i])) {
            fprintf(stderr, "Memory allocation failed.\n");
            freeTree(root);
            return 1;
        }
    }

    printf("Inorder:");
    inorder(root);
    printf("\nEnter a key to search: ");

    if (!readKey(&key))
        printf("Invalid integer.\n");
    else if (search(root, key))
        printf("%d found in BST.\n", key);
    else
        printf("%d not found in BST.\n", key);

    freeTree(root);
    return 0;
}
