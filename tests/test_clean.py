import pandas as pd

from disruptions.clean import clean_disruptions


def make_df(durations, end_times=None):
    n = len(durations)
    return pd.DataFrame(
        {
            "start_time": pd.to_datetime(["2025-01-06 08:00:00"] * n),
            "end_time": pd.to_datetime(end_times or ["2025-01-06 09:00:00"] * n),
            "duration_minutes": durations,
        }
    )


def test_drops_rows_without_an_end_time():
    df = make_df([30, None], end_times=["2025-01-06 08:30:00", None])
    assert clean_disruptions(df)["duration_minutes"].tolist() == [30]


def test_drops_disruptions_of_zero_minutes():
    df = make_df([0, 1, 45])
    assert clean_disruptions(df)["duration_minutes"].tolist() == [1, 45]


def test_keeps_very_long_disruptions():
    df = make_df([31351])
    assert clean_disruptions(df)["duration_minutes"].tolist() == [31351]


def test_does_not_change_the_input():
    df = make_df([0, 45])
    original = df.copy()

    clean_disruptions(df)

    pd.testing.assert_frame_equal(df, original)
