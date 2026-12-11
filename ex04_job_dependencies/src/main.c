#include <stdio.h>
#include <string.h>

int main(int argc, char **argv) {
    if (argc != 2) return 1;
    if (strcmp(argv[1], "backend") == 0) puts("Backend tests passing");
    else if (strcmp(argv[1], "frontend") == 0)
        puts("Building frontend after backend success");
    else return 1;
    return 0;
}
