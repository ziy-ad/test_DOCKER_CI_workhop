#!/usr/bin/env python3
"""Generate the GitHub Actions lab solutions in their grader-expected folders."""

import argparse
import sys
from pathlib import Path
from typing import Dict


SOLUTIONS: Dict[str, Dict[str, str]] = {
    "ex00_github_actions_hello_workflow": {
        ".github/workflows/hello.yml": """\
name: Hello ZeroOps
on: push

jobs:
  hello:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: gcc src/main.c -o program
      - run: ./program
""",
        "src/main.c": """\
#include <stdio.h>

int main(void) {
    puts("Welcome to ZeroOps!");
    return 0;
}
""",
    },
    "ex01_github_actions_build_pipeline": {
        "build.yml": """\
name: C Build Pipeline
on: push

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: gcc --version
      - run: pwd
      - run: ls -la
      - run: gcc src/main.c -o program
      - run: ./program
""",
        "src/main.c": """\
#include <stdio.h>

int main(void) {
    puts("C build completed");
    return 0;
}
""",
    },
    "ex02_multi_step_workflow": {
        "workflow.yml": """\
name: GitHub Context Variables
on: push

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Build and report CI context
        env:
          BUILD_REPOSITORY: ${{ github.repository }}
          BUILD_BRANCH: ${{ github.ref_name }}
          BUILD_SHA: ${{ github.sha }}
        run: |
          gcc src/main.c -o program
          ./program
""",
        "src/main.c": """\
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    printf("Repository: %s\\n", getenv("BUILD_REPOSITORY"));
    printf("Branch: %s\\n", getenv("BUILD_BRANCH"));
    printf("Commit: %s\\n", getenv("BUILD_SHA"));
    return 0;
}
""",
    },
    "ex03_multi_job_pipeline": {
        "workflow.yml": """\
name: Multi-Job Pipeline
on: push

jobs:
  backend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: gcc src/main.c -o program
      - run: ./program backend

  frontend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: gcc src/main.c -o program
      - run: ./program frontend
""",
        "src/main.c": """\
#include <stdio.h>
#include <string.h>

int main(int argc, char **argv) {
    if (argc != 2) return 1;
    if (strcmp(argv[1], "backend") == 0) puts("Testing backend");
    else if (strcmp(argv[1], "frontend") == 0) puts("Testing frontend");
    else return 1;
    return 0;
}
""",
    },
    "ex04_job_dependencies": {
        "workflow.yml": """\
name: Job Dependencies
on: push

jobs:
  backend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: gcc src/main.c -o program
      - run: ./program backend

  frontend:
    needs: backend
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: gcc src/main.c -o program
      - run: ./program frontend
""",
        "src/main.c": """\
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
""",
    },
    "ex05_workflow_triggers": {
        "workflow.yml": """\
name: Pull Request and Main Build
on:
  pull_request:
  push:
    branches:
      - main

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: gcc src/main.c -o program
      - run: ./program
""",
        "src/main.c": """\
#include <stdio.h>

int main(void) {
    puts("Pull request or main branch build passed");
    return 0;
}
""",
    },
    "ex06_the_broken_pipeline": {
        "06a_colons.yml": """\
name: Fix Colons
on: push

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v4
      - run: echo Hello
      - run: gcc src/main.c -o program
      - run: ./program
""",
        "06b_indentation.yml": """\
name: Fix Indentation
on: push

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: gcc src/main.c -o program
      - run: ./program
""",
        "06c_key_name.yml": """\
name: Fix Key Name
on: push

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: gcc src/main.c -o program
      - run: ./program
""",
        "src/main.c": """\
#include <stdio.h>

int main(void) {
    puts("The repaired workflow built and ran C");
    return 0;
}
""",
    },
    "ex07_marketplace_actions": {
        "workflow.yml": """\
name: Build and Upload C Program
on: push

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: gcc src/main.c -o program
      - run: ./program
      - uses: actions/upload-artifact@v4
        with:
          name: c-program
          path: program
""",
        "src/main.c": """\
#include <stdio.h>

int main(void) {
    puts("This executable was built by CI");
    return 0;
}
""",
    },
    "ex08_environment_variables": {
        "workflow.yml": """\
name: C Build with Environment Variables
on: push

jobs:
  build:
    runs-on: ubuntu-latest
    env:
      PROJECT_NAME: ZeroOps Workshop
      AUTHOR: Workshop Participant
    steps:
      - uses: actions/checkout@v4
      - run: gcc src/main.c -o program
      - run: ./program
""",
        "src/main.c": """\
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    const char *project = getenv("PROJECT_NAME");
    const char *author = getenv("AUTHOR");
    if (project == NULL || author == NULL) return 1;
    printf("%s by %s\\n", project, author);
    return 0;
}
""",
    },
    "ex09_secrets": {
        "workflow.yml": """\
name: Use API Key Secret Safely
on: push

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: gcc src/main.c -o program
      - name: Report API key length
        env:
          API_KEY: ${{ secrets.API_KEY }}
        run: ./program
""",
        "src/main.c": """\
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void) {
    const char *api_key = getenv("API_KEY");
    if (api_key == NULL) return 1;
    printf("API key length: %zu\\n", strlen(api_key));
    return 0;
}
""",
    },
    "ex10_final_challenge": {
        "workflow.yml": """\
name: Final C CI Challenge
on:
  pull_request:
  push:
    branches:
      - main

env:
  PROJECT_NAME: ZeroOps

jobs:
  build-and-test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Print project
        run: 'echo "Project: $PROJECT_NAME"'
      - name: Build C program
        run: gcc src/main.c -o program
      - name: Test program output
        run: test "$(./program)" = "C CI tests passed"
      - name: Report success
        run: echo "Pipeline success!"
""",
        "src/main.c": """\
#include <stdio.h>

int main(void) {
    puts("C CI tests passed");
    return 0;
}
""",
    },
}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate all GitHub Actions CI lab solutions."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent,
        help="directory where the exXX solution folders should be created "
        "(default: the script's directory)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="overwrite generated solution files that already exist",
    )
    args = parser.parse_args()
    root = args.root.expanduser().resolve()

    existing = [
        root / exercise / relative_path
        for exercise, files in SOLUTIONS.items()
        for relative_path in files
        if (root / exercise / relative_path).exists()
    ]
    if existing and not args.force:
        print(
            "Refusing to overwrite existing files. Use --force to replace them:",
            file=sys.stderr,
        )
        for path in existing:
            print(f"  {path}", file=sys.stderr)
        return 1

    for exercise, files in SOLUTIONS.items():
        for relative_path, content in files.items():
            path = root / exercise / relative_path
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)

    print(f"Created solutions for {len(SOLUTIONS)} CI labs under {root}:")
    for exercise, files in SOLUTIONS.items():
        print(f"  {exercise}/ ({', '.join(files)})")
    print("\nPush each generated exXX folder to your linked GitHub repository.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

