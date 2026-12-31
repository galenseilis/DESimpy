"""Check the delivery trace of the event latency example."""

from __future__ import annotations

import runpy
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import pytest


def test_event_latency(capsys: pytest.CaptureFixture[str]) -> None:
    """Verify overlapping sends and the exclusive delivery deadline."""
    example = Path(__file__).resolve().parents[3] / "examples" / "simpy" / "latency.py"
    runpy.run_path(str(example), run_name="__main__")

    # The first message is still in transit when the second is sent.
    # A delivery at exactly 100 is outside the simulation window.
    assert capsys.readouterr().out.splitlines() == [
        f"Sent at {sent}, received at {sent + 10}" for sent in range(5, 90, 5)
    ]
