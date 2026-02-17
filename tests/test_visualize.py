import os
import tempfile

import pandas as pd
from visualize_core import plot_categorical, plot_numeric


def test_plot_numeric_and_categorical_creates_files():
    # create a small dataframe
    df = pd.DataFrame({
        "age": [23, 35, 19, 45, 34, 28, 22, 60, 41, 30],
        "gender": ["F", "M", "F", "M", "F", "M", "F", "M", "M", "F"],
    })

    with tempfile.TemporaryDirectory() as tmpdir:
        num_out = os.path.join(tmpdir, "age.png")
        cat_out = os.path.join(tmpdir, "gender.png")

        plot_numeric(df["age"], "age", num_out, bins=5)
        plot_categorical(df["gender"].astype(str), "gender", cat_out, top_n=10)

        assert os.path.exists(num_out), "Numeric plot file was not created"
        assert os.path.exists(cat_out), "Categorical plot file was not created"
