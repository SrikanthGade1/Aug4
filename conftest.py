import json
import pytest
import subprocess
import webbrowser
import os
import platform
from pathlib import Path

@pytest.fixture(scope="session")
def config():
    config_path = Path(__file__).parent / "config" / "config.json"
    with open(config_path) as f:
        return json.load(f)

def open_allure_report():
    report_dir = os.path.abspath("allure-report")
    # Open in default browser
    if platform.system() == "Windows":
        webbrowser.open(f"file:///{report_dir}/index.html")
    else:
        webbrowser.open(f"file://{report_dir}/index.html")

@pytest.hookimpl(tryfirst=True)
def pytest_sessionfinish(session, exitstatus):
    """Hook to run after all tests finish."""
    try:
        subprocess.run(["allure", "generate", "allure-results", "--clean", "-o", "allure-report"], check=True)
        open_allure_report()
    except Exception as e:
        print("Failed to generate or open Allure report:", e)
