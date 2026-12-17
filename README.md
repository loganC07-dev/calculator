# Batch Calculator (SCCM4910 DevOps)

## Description
A program that can batch process calculations from a CSV file. Program takes an input CSV file and reads the operation to perform, and then performs the calculation and outputs the result or error to an output CSV. Errors are caught and also logged to this file.

## Acceptance Criteria
- The program can perform addition, subtraction, division and multiplication. Whitespace is trimmed on the input lines.
- The program should be able to handle positive and negative numbers, decimals. It should also handle zero division appropriately. 
- The result will always return 3 values. The first value will be the status: "OK" or "ERROR". The second will return either the result or it will return nothing in the event of an error / will return "". Finally, the third value will return the error code. On a successful operation it will return nothing / "". 
- Handles the errors in the specified order: UNKNOWN_OPERATION, INVALID_NUMBER then DIVISION_BY_ZERO. Bad inputs must return the error result without causing a crash.
- The program keeps the original arithmetic functions and calculator working. Files imported must not start keyboard prompts.

## Acknowledgements
- Reused lab work: The four arithmetic functions and terminal calculator file (calculator.py) and existing unit tests, check.sh and workflow templates are carried over from previous lab repositories.
- batch_runner.py and batch_calculator.py, sample CSV files in 'data/', and 'EVIDENCE.md' have been provided from Moodle.
Permitted AI use: I used AI within the bounds permitted in the assignment. It was used during the configuration of the smoke tests. I wrote the code myself, but got the AI tool Gemini to explain what exactly was expected of the smoke test. I can confirm the advice given by Gemini was correct, and the code I wrote myself functioned as expected locally. Github actions was also passed by my smoke test.

## How to run it
Must have python 3.12.3
Run: ./run.sh

## How to test it
Activate virtual environment using 
source /opt/python-venv/sccm-4910/bin/activate
Run: ./check.sh

This will run all the unit tests

## How to enable the pre-commit hook
Give the scripts executable permission and then copy the hook into .git/hooks. This can be done by running the following commands:
chmod +x check.sh hooks/pre-commit
cp hooks/pre-commit .git/hooks/pre-commit

## Running with Docker / Podman
Environment: Podman 4.9.3
Uses python:3.11-slim base image.

Build command: podman build -t batch-calculator:v1 .
Next, make the temporary directory to store your outputs. This is done by running command: mkdir -p out
To run with normal input: podman run --rm -v "$(pwd)/data:/app/data" -v "$(pwd)/out:/app/out" batch-calculator:v1 python batch_runner.py /app/data/normal.csv /app/out/normal-results.csv
To run with mixed input: podman run --rm -v "$(pwd)/data:/app/data" -v "$(pwd)/out:/app/out" batch-calculator:v1 python batch_runner.py /app/data/mixed.csv /app/out/mixed-results.csv

To run container smoke test:
podman build -t calculator:ci .
mkdir -p out
podman run --rm -v "$(pwd)/smoke:/app/smoke" -v "$(pwd)/out:/app/out" calculator:ci python batch_runner.py /app/smoke/input.csv /app/out/smoke-results.csv
diff -u smoke/expected.csv out/smoke-results.csv

## Release Notes (cw-v1.0)
- Added 'process_calculation' in 'batch_calculator.py'. This handles the CSV batch operations and handles errors as expected.
- Added unit tests in 'test_batch_calculator.py'.
- Reconfigured check.sh and created a pre-commit hook in hooks/pre-commit. This allows for automated local testing. The hook runs before local git commit.
- Configured 'Dockerfile' (from existing lab) and updated '.dockerignore' (Also from existing lab.). Updated existing Github actions workflow with a container smoke test.