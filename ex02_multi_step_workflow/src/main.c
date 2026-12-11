#include <stdio.h>
#include <stdlib.h>

int main(void) {
    printf("Repository: %s\n", getenv("BUILD_REPOSITORY"));
    printf("Branch: %s\n", getenv("BUILD_BRANCH"));
    printf("Commit: %s\n", getenv("BUILD_SHA"));
    return 0;
}
