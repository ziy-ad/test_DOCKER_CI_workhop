#include <stdio.h>
#include <string.h>

int main(int argc, char **argv) {
    if (argc != 2) return 1;
    if (strcmp(argv[1], "backend") == 0) puts("Testing backend");
    else if (strcmp(argv[1], "frontend") == 0) puts("Testing frontend");
    else return 1;
    return 0;
}
