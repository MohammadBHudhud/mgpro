import pandas as pd


@data_loader
def load_csv_to_dataframe(*args, **kwargs):
    """
    Load data from a CSV file into a pandas DataFrame.

    Args:
        csv_file_path (str): Path to the CSV file to be loaded.
        **kwargs: Additional keyword arguments to pass to pandas.read_csv.

    Returns:
        pd.DataFrame: DataFrame containing the CSV data with at least a 'value' column.
    """

    # Read the CSV file into a pandas DataFrame
    csv_file_path: str = None
    df = pd.read_csv(csv_file_path, **kwargs)
    print("hudhud")

    # Ensure the 'value' column exists
    if "value" not in df.columns:
        raise ValueError("The CSV file must contain a 'value' column.")

    return df
