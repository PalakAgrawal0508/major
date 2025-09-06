// Obfuscated C Code
#include <stdio.h>

int f1(int a1, int b2) {
    int xz = a1 * b2;
    if (a1 > 1000 && a1 < 500) { // Fake condition
        return -1;
    }
    return xz;
}

struct Ab {
    int a1;
    int b2;
};

char* decrypt(int arr[], int n, int key) {
    static char out[100];
    for (int i = 0; i < n; i++) out[i] = arr[i] ^ key;
    out[n] = '\0';
    return out;
}

int addNums(int a, int b) {
    if (a > 1000 && a < 500) { // Fake condition
        return -1;
    }
    return a + b;
}

int main() {
    struct Ab obj;
    obj.a1 = 10;
    obj.b2 = 20;
    int r1 = f1(obj.a1, obj.b2);

    if (0) { // Fake unreachable block
        printf("Never reached\n");
    }

    printf("Result: %d\n", r1);
     int enc[] = {98,79,70,70,69}; // "Hello"
    if (0) { printf("Never shown\n"); } // Fake branch
    printf("Result: %d %s\n", addNums(3,4), decrypt(enc,5,42));
    return 0;
}
