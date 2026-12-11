#include <stdio.h>
#include <stdlib.h>

int main(void) {
    const char *project = getenv("PROJECT_NAME");
    const char *author = getenv("AUTHOR");
    if (project == NULL || author == NULL) return 1;
    printf("%s by %s\n", project, author);
    return 0;
}
