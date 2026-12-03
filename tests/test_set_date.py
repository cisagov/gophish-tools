"""Tests for the set_date campaign window function.

The set_date function widens an assessment window around each campaign. A
start date only ever moves earlier and an end date only ever moves later, so
the assessment always spans every campaign it contains.
"""

# Standard Python Libraries
from types import SimpleNamespace

# cisagov Libraries
from util.set_date import set_date

EARLY = "2026-06-01T09:00:00-04:00"
LATE = "2026-06-10T09:00:00-04:00"


def test_start_date_set_when_absent():
    """Set the start date when the assessment has none."""
    assessment = SimpleNamespace(start_date=None, end_date=None)
    set_date("start_date", assessment, EARLY)
    assert assessment.start_date == EARLY


def test_end_date_set_when_absent():
    """Set the end date when the assessment has none."""
    assessment = SimpleNamespace(start_date=None, end_date=None)
    set_date("end_date", assessment, LATE)
    assert assessment.end_date == LATE


def test_start_date_moves_earlier():
    """Keep the earliest start when a campaign begins before the assessment."""
    assessment = SimpleNamespace(start_date=LATE, end_date=None)
    set_date("start_date", assessment, EARLY)
    assert assessment.start_date == EARLY


def test_start_date_not_moved_later():
    """Keep the existing start when a campaign begins after it."""
    assessment = SimpleNamespace(start_date=EARLY, end_date=None)
    set_date("start_date", assessment, LATE)
    assert assessment.start_date == EARLY


def test_end_date_moves_later():
    """Keep the latest end when a campaign finishes after the assessment."""
    assessment = SimpleNamespace(start_date=None, end_date=EARLY)
    set_date("end_date", assessment, LATE)
    assert assessment.end_date == LATE


def test_end_date_not_moved_earlier():
    """Keep the existing end when a campaign finishes before it."""
    assessment = SimpleNamespace(start_date=None, end_date=LATE)
    set_date("end_date", assessment, EARLY)
    assert assessment.end_date == LATE
