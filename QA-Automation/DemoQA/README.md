
# DemoQA - Form Test Automation

## Project Overview

Functional web test automation using Python and Playwright to validate the DemoQA practice form.

## Technologies

- Python
- Playwright
- Visual Studio Code
- Windows 11
- GitHub

## Application Under Test

https://demoqa.com/automation-practice-form

## Test Case: QA-AUTO-001

### Objective

Validate the automated completion and submission of the practice form.

### Test Coverage

- Form field interactions.
- Gender selection.
- Date of birth selection.
- Subject selection.
- File upload.
- State and city selection.
- Form submission.
- Confirmation modal verification.

## State and City Coverage

| State | Cities |
|---|---|
| NCR | Delhi, Gurgaon, Noida |
| Uttar Pradesh | Agra, Lucknow, Merrut |
| Haryana | Karnal, Panipat |
| Rajasthan | Jaipur, Jaiselmer |

**Total coverage: 4 states and 10 cities.**

## Installation

```bash
pip install playwright
python -m playwright install
```

## Test Execution

```bash
python test_demoqa_form.py
```

## Test Results

| Validation | Result |
|---|---|
| Form completion | PASS |
| State selection | PASS |
| City selection | PASS |
| Form submission | PASS |
| Confirmation modal displayed | PASS |

**Overall observed result: PASS**

Results are supported by video evidence and terminal output. Individual code assertions have not been independently verified.

## Project Evidence

- Python automation script.
- PDF test report.
- Video recording.
- Terminal execution log.

## Skills Demonstrated

- QA Automation
- Functional Testing
- Web Testing
- Test Documentation
- Evidence Collection
- Test Result Reporting

## Author

Angel

QA Testing | Manual Testing | Test Automation
