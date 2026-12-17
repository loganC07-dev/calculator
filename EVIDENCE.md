# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: f63750030b91a7975f373eaeffd88195777797cd
- Reused lab files, tests and examples: calculator.py, test_calculator.py, ci.yml. Also used supplied files: batch_runner.py, batch_calculator.py, data, and evidence.md.
- Feature branch and PR: coursework | https://github.com/loganC07-dev/calculator/pull/5 | saved in evidence/pull_request.pdf
- Self-review: I checked the diff and realised that I accidentally pushed RHistory and DS_Store, so I removed those from git add. I removed a duplicate ci.yml in the root directory. I verfified all test-cases pass in test_batch_calculator.py

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: R1 and R5. In test_batch_calculator.py I ran the test_process_calculation_add function / test.
- Expected result and actual failure: I expect the test to fail as I have not yet coded the batch_calculator.py for any operations. It should hopefully return an error. The test [process_calculation("add", "10", "20")] indeed returned a NotImplementedError: Complete process_calculation for the coursework.
- Before/fix commits: Before: ca51cdb6d73d77a3e04fde92bf0918071918bbe6 After: bfbabe6bdae71fd3b66782d7d184f130599cd9e9
- Failing/passing local runs: python3 -m pytest -v. The fail / before fix was saved in evidence/local-before.txt. The passed result after fix was saved in evidence/local-after.txt.
- Failing/passing CI runs: 
Failed CI run: https://github.com/loganC07-dev/calculator/actions/runs/49069391512 | ca51cdb6d73d77a3e04fde92bf0918071918bbe6 | Saved in evidence/ci-before.pdf and evidence/local-before.txt
Passed CI run: https://github.com/loganC07-dev/calculator/actions/runs/49071514338 | bfbabe6bdae71fd3b66782d7d184f130599cd9e9 | Saved in evidence/ci-after-summary.pdf, evidence/ci-after.pdf and evidence/local-after.txt
- CI diagnosis: 
Event: pushing to the courswork branch
Runner: ubuntu-26.04 (https://github.com/actions/runner-images/releases/tag/ubuntu26%2F20261129.15)
Job: tests
Failed step: run the tests
Useful log message: FAILED test_batch_calculator.py::test_process_calculation_add - NotImplemente.. (in local-before.txt)
Cause and implementation fix: process_calculation raised the NotImplementedError because I had not yet implemented the function body code yet. I fixed it by implementing the function body.


## 3. Repeatable checks and local hook

- Common check script: Path is check.sh and it is invoked using './check.sh' in the repository root.
- Prerequisites and hook installation: Documented in README.md under section #how to test and #how to enable pre-commit hook.
- Blocked commit attempt: 
Blocked Base Commit: 4e7692554fedf0462b017b02d048c7c1e3a34426
Blocked commit log: evidence/hook-blocked.txt - Committing the staged files was blocked as check.sh failed.
- Permitted commit after the fix: 
Permitted Commit: e0fd16a4974dd7c18f7299a9ea4a55c2728e20e1
Permitted commit log: evidence/hook-allowed.txt - The ./check.sh ran all pytests without error, so the commit ran succesfully and wasnt blocked by the pre-commit hook.
- Hook limitations and independent CI checks: The hook is useful locally as it can help catch failing tests locally without it ever being uploaded to github. However, this hook alone is slightly limited as it is not shared when using git clone and needs manual setup. Furthermore, you can technically bypass this hook by using --no-verify tag. This means that the github actions (through the ci workflow) must always run check.sh in a clean environment to catch failed tests before merging.

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: 
python3 batch_runner.py data/normal.csv - Normal csv finished with 0 errors.
python3 batch_runner.py data/mixed.csv evidence/mixed-results.csv - Mixed csv processed 8 records, failed 4 and succeeded 4. Outputs saved to evidence/mixed-results.csv and evidence/mixed-run.txt
- Container build/run commands and image tag: Image tag I used was 'batch-calculator:v1'. This has been documented in the README.md section 'Running with Docker / Podman'
Build: 'docker build -t batch-calculator:v1 .'
To run with the normal input, use commands: 'docker run --rm -v "$(pwd)/data:/app/data" -v "$(pwd)/out:/app/out" batch-calculator:v1 python batch_runner.py /app/data/normal.csv /app/out/normal-results.csv'
To run with the mixed input, use commands: 'docker run --rm -v "$(pwd)/data:/app/data" -v "$(pwd)/out:/app/out" batch-calculator:v1 python batch_runner.py /app/data/mixed.csv /app/out/mixed-results.csv' - I have saved my runs to evidence/docker-mixed-results.csv and evidence/docker-mixed-run.txt

- Input/output transfer: Containers are isolated and can't see files on your computer. This is solved by using bind mounts (-v flags) which links folders from your computer directly to the folders in container. 
-v "$(pwd)/data:/app/data" maps my local data/ folder into the container as /app/data.
-v "$(pwd)/out:/app/out" maps my local out/ folder to /app/out which allows the container to save files directly to my local PC. In this case, batch_runner.py writes to /app/out/mixed-results.csv which then saves directly to out/mixed-results.csv in my local computer
This is important to understand as once the container exits, the files are not wiped with the --rm command.
- Mixed-run interpretation:4 tests passed as they did not return an error result. Row 2 failed because it attempted to divide a number by 0. A failed row does not crash the program / abort, it simply keeps running which is what is expected.
- Python version and Docker environment: Python 3.12.3 and podman version 4.9.3

## 5. Container checks in CI during development

- Checked-out source commit and CI run: 
Hash: 8d09d472b67f74b241601aa742d21805abbaae27
https://github.com/loganC07-dev/calculator/actions/runs/50113188176
Saved file: evidence/SmokeEvidence.pdf
- Test gate, image build and smoke-test outcomes:
Step 'Run the tests' ('./check.sh'): Passed with exit status 0, which means all pytest tests passed without crash or error.
Step 'Build container image' ('podman build -t calculator:ci .') : Passed with exit status 0. This means it built and tagged localhost/calculator:ci
Step 'Run container smoke test' ('podman run' + 'diff -u'): Passed with exit status 0. Outputted: 'Processed 4 records: 4 succeeded, 0 failed' and 'diff -u' did not print anything, meaning no difference between expected result and outputted result.
CI extract:
STEP 3/6: COPY calculator.py .
STEP 4/6: COPY  batch_calculator.py . 
STEP 5/6: COPY batch_runner.py .
STEP 6/6: CMD ["python", "batch_runner.py"]

Processed 4 records: 4 succeeded, 0 failed.
- Smoke fixture and expected-output check: 
Image tag: 'calculator:ci'
Image fixture path: 'smoke/input.csv' (This contains the 4 valid calculations. Covers all required arithmetic operations)
Expected output path: 'smoke/expected.csv' (Contains the expected header row,status,result,error_code' and 4 'OK' result rows.)
What is asserted: The container firstly mounts smoke/ and out/. It then runs 'batch_runner.py'. This then writes /app/out/smoke-results.csv. Finally, 'diff -u smoke/expected.csv out/smoke-results.csv'  ensures that the output file matches expected rows by comparing differences between files.
- Failure handling: 
Why failed tests stop the build: Github actions runs each step in order. If any of the jobs exit with 1 or a non-zero status, it stops immediately. For example, if './check.sh' failed, it would then stop before continuing with any other jobs.
Why wrong output fails CI: In the smoke-test, if the output differs from smoke/expected.csv (compared using diff -u smoke/expected.csv out/smoke-results.csv), diff -u exits with something other than 0, which fails the CI job as explained above

No private tokens are included in this local CI build. However, if any project I made were to access private tokens or other sensitive information, you can store access tokens 'Repository Secrets' in Github. This can then be accessed via ${{ secrets.* }} during runtime.
## 6. Reproduction notes

- Checkout tested during development: 87c8561bab90dc84da05bd5fcb928103ada50da2
- Documented setup and commands tried: I followed all the README.md sections. Specifically: 'How to run it', 'How to test it', 'How to enable pre-commit hook' and 'Running with Docker/Podman' from a git clone.
- Outcome and any limitations: All commands ran without error. All batches generated the expected CSVs and the pre commit hook installed as expected and ran as expected. Podman images build and smoke tests passed with no difference between expected.csv. Limitations: requires python 3.12.3, pytest, the virtual envrionment and Podman 4.9.3.

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
