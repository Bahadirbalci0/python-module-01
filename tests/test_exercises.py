"""Runs the exercises and checks their output."""

from pathlib import Path
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parent.parent


def run(
    script: str, *args: str, stdin: str = ""
) -> subprocess.CompletedProcess[str]:
    """Run one exercise and return its result."""
    return subprocess.run(
        [sys.executable, "-X", "utf8", script, *args],
        cwd=ROOT, input=stdin, capture_output=True, encoding="utf-8",
    )


@pytest.mark.parametrize(
    "script, expected",
    [
        ("ex0/ft_garden_intro.py", "Plant: Rose\nHeight: 25cm\nAge: 30 days"),
        ("ex1/ft_garden_data.py", "Cactus: 15cm, 120 days old"),
        ("ex2/ft_plant_growth.py", "Growth this week: 5.6cm"),
        ("ex3/ft_plant_factory.py", "Created: Oak: 200.0cm, 365 days old"),
        ("ex4/ft_garden_security.py",
         "Current state: Rose: 25.0cm, 30 days old"),
        ("ex5/ft_plant_types.py", "Tomato: 47.0cm, 30 days old"),
        ("ex5/ft_plant_types.py", "Rose is blooming beautifully!"),
        ("ex6/ft_garden_analytics.py",
         "Stats: 0 grow, 0 age, 1 show\n 1 shade"),
        ("ex6/ft_garden_analytics.py", "Unknown plant: 0.0cm, 0 days old"),
    ],
)
def test_exercise(script: str, expected: str) -> None:
    result = run(script)
    assert result.returncode == 0, result.stderr
    assert expected in result.stdout
