"""Remove disruptions the model cannot learn from."""

import logging

import pandas as pd

logger = logging.getLogger(__name__)


def clean_disruptions(df: pd.DataFrame) -> pd.DataFrame:
    """Return a copy without unfinished disruptions and without disruptions of 0 minutes.

    Long disruptions stay, however long they are.
    """
    has_end = df["end_time"].notna()
    lasted = df["duration_minutes"] > 0
    logger.info("Dropped %d rows without an end_time", (~has_end).sum())
    logger.info("Dropped %d rows with a duration of 0 minutes", (has_end & ~lasted).sum())
    return df[has_end & lasted].copy()
