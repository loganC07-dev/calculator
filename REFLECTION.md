## Design Choice
One design choice I made in my code was specifically in my batch_calculator.py. When handling errors (UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO) in process_calculation, I chose to use if statements in sequential order to ensure that errors are returned with the correct priority. Since python is an interpreted language, I can validate each condition in order, and then return the error message if the condition is met. This ensures the following if statements do not run, as return ends the function.

## My tests
During the development of my project, I had two test files - test_batch_calculator.py and test_calculator.py - which performed specific test functions using pytest. test_calculator.py directly tested the functions in my calculator.py. This ensured each function (add, subtract, multiply and divide) passed specific unit tests.

My next test file was test_batch_calculator.py - this tested that the function in batch_calculator.py (process_calculation) passed specific unit tests. As taught in our lectures, just because a unit test is passed, it does not mean that the program is correct or works as expected. It just means that the specific test was passed. I tested a wide range of conditions, such as error priority, decimals, negatives and whitespace. 

## How I diagnosed a failure
During the development of my project, the test_process_calculation_add in test_batch_calculator.py failed. I recorded the failing commit and CI run from github workflows. I diagnosed the failure by reading the reported error from pytest (and I could also have seen the error message in the run the tests step in github actions). It failed with NotImplementedError, and then explained that I have to complete process_calculation. I then implemented the function body in batch_calculator.py, ran the pytests again, and recorded the resulting fixed CI commit.

## Consistency between CI and my own computer
I used ./check.sh both on hooks/pre-commit (local ci check) and .github/workflows/ci.yml. This kept all the checks identical.  Using the same ./check.sh script strictly ensures that the tests run with the exact same flags and conditions. CI was needed instead of just local hook because local hooks are not copied when someone runs git clone. Local hooks can also be bypassed using the tag --no-verify, which would allow broken code to be pushed to github and possibly main.

Locally, ./check.sh ran automatically (through my configured hook) before commits. This immediately gave feedback before pushing code to github.

In CI, my .github/workflows/ci.yml would also run ./check.sh in an ubuntu runner everytime code was pushed or a pull request was created. 

## Containers
I packaged the app with podman using a Dockerfile. The dockerfile then built a container image from python:3.11-slim and the -v flag in podman run bound virtual directories in the container to actual directories in my machine. In .github/workflows/ci.yml, my smoke test ran diff -u smoke/expected.csv out/smoke-results.csv - this ensured that even if the program exited cleanly, the outputted results matched expected values.

## Next Improvement
I would add more operations, such as power or square root, in calculator.py. I would then connect them to process_calculation in batch_calculator.py so that I can process more advanced calculations. I would then write new unit tests for added operations in test_calculator.py and test_batch_calculator.py. These tests would automatically run in ./check.sh. I could then add a row for them in smoke/input.csv and smoke/expected.csv so that the smoke test will verify them automatically.