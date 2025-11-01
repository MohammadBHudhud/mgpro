import pandas as pd


@transformer
def append_new_to_value_column(data: pd.DataFrame, *args, **kwargs):
    """
    Appends '_new' to each entry in the 'value' column of the DataFrame.

    Args:
        data (pd.DataFrame): Input DataFrame containing at least a 'value' column.

    Returns:
        pd.DataFrame: DataFrame with the 'value' column modified by appending '_new' to each entry.
    """

    # Check if 'value' column exists in the DataFrame
    if "value" not in data.columns:
        raise KeyError("The input DataFrame must contain a 'value' column.")

    # Append '_new' to each entry in the 'value' column
    data["value"] = data["value"].astype(str) + "_new"

    return data
