import pandas as pd


@transformer
def process_data(*args, **kwargs):
    """
    Ingests a pandas DataFrame, performs transformations, and returns the modified DataFrame.

    Args:
        data (pd.DataFrame): Input DataFrame containing the data to process.
        **kwargs: Additional keyword arguments if needed.

    Returns:
        pd.DataFrame: Transformed DataFrame with applied modifications.
    """

    # Example transformation: Add a new column based on existing data
    # Replace or extend this logic as per your specific use case

    # Check if required columns exist
    data: pd.DataFrame = None
    required_columns = ["column1", "column2"]
    missing_columns = [col for col in required_columns if col not in data.columns]
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    # Perform transformation: create a new column 'new_column' as sum of 'column1' and 'column2'
    data["new_column"] = data["column1"] + data["column2"]

    # Example filter: keep only rows where 'column1' is greater than a threshold
    threshold = kwargs.get("threshold", 0)
    data = data[data["column1"] > threshold]

    # Return the transformed DataFrame
    return data
