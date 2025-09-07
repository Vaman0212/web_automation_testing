# Web Automation Framework

This Web Automation Framework is a Python-based solution designed to automate browser interactions, web application testing, and UI validations. Built using Selenium, Pytest, and Allure Reporting, this framework offers a powerful and scalable way to automate web tests and generate detailed reports.

## Getting started

Install Python 3.8+ and Install packages in a virtual environment using pip and venv.

### Create and Use Virtual Environments

**Create a new virtual environment**

Windows:

```bash
virtualenv venv
```

macOS:

```bash
python3 -m venv .venv
```

**Activate a virtual environment**

Windows:

```bash
venv\Scripts\Activate
```

macOS:

```bash
source .venv/bin/activate
```

**Now install the packages**

```bash
pip install -r requirements.txt
```

## Getting started with Allure Pytest

Generate beautiful HTML reports using [Allure Report](https://allurereport.org/docs/pytest/) and your [pytest](https://docs.pytest.org/en/stable/) tests.

**Run tests**

When running your tests, specify a path for the test results directory in the `--alluredir` command-line argument.

```bash
pytest --alluredir allure-results
```

This will save necessary data into the test results directory. If the directory already exists, the new files will be added to the existing ones, so that a future report will be based on them all.

**Generate a report**

Finally, run Allure to convert the test results into an HTML report. This will automatically open your browser to view the report.

```bash
allure serve allure-results
```

**Generate the** `requirements.txt` **file**

```bash
pip freeze > requirements.txt
```
