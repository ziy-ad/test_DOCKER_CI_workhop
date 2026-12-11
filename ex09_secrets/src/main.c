#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void) {
    const char *api_key = getenv("API_KEY");
    if (api_key == NULL) return 1;
    printf("API key length: %zu\n", strlen(api_key));
    return 0;
}
