import gradio as gr
import pandas as pd
import polars as pl
import io
from EDA import EDA
import time
import matplotlib.pyplot as plt
import seaborn as sns

def process_csv(file):
    """
    Reads an uploaded CSV file and returns its content as a Pandas DataFrame.
    """
    if file is None:
        return "Please upload a CSV file."
    
    # file_bytes = file.read()
    # if file.name.endswith('csv'):
    #     df = pl.read_csv(io.BytesIO(file_bytes))
    # else:
    #     df = pl.read_excel(io.BytesIO(file_bytes))
    # return df


    # Ensure the file pointer is at the start of the file
    # file.seek(0)
    
    # Read the file content and decode it
    # file_content = file.read()
    # file_string = io.StringIO(file_content.decode('utf-8'))
    
    # Read the CSV into a pandas DataFrame
    df = pl.read_csv(file.name, infer_schema_length=10000, ignore_errors=True) if file.name.endswith('.csv') else pl.read_excel(file.name)
    data = EDA(df)
    data.null_values()
    return df

def plot_graph(x):
    import matplotlib.pyplot as plt
    import seaborn as sns
    import numpy as np

    # Sample data
    categories = ['A', 'B', 'C', 'D']
    values = [23, 45, 56, 78]

    # Create a bar plot
    plt.figure(figsize=(10, 6))
    sns.barplot(x=categories, y=values, palette='viridis')
    plt.title('Sample Bar Plot')
    plt.xlabel('Categories')
    plt.ylabel('Values')
    plt.grid(axis='y')

    # Return the plot
    return plt.gcf()

def ingest_data():
# Create the Gradio interface
    iface = gr.Interface(
        fn=process_csv,
        inputs=gr.File(label="Upload CSV File"),
        outputs='text', # Use gr.DataFrame to display the DataFrame neatly
        title="CSV File Uploader",
        description="Upload a CSV file and view its content."
    )

    iface.launch(share=True)

    time.sleep(5)
    iface.close()

# gr_plot = gr.Interface(
#     fn=plot_graph,
#     inputs=gr.Dropdown(["scatterplot", "histogram", "boxplot"], label="Choose Plot Type"),
#     outputs=gr.Plot(), # Use gr.DataFrame to display the DataFrame neatly
#     title="CSV File Uploader",
#     # description="Upload a CSV file and view its content."
# )

# Launch the Gradio app


# gr_plot.launch()