"""
RAG Pipeline

Assembled from your step-by-step solutions.
"""

import numpy as np

# Step 1 - load_text_file
def load_text_file(path):
    # TODO: read a UTF-8 text file at `path` and return its contents as one string.
    with open(path,newline="", mode ="r",encoding = "utf-8") as file:
        content = file.read()
        return content

# Step 2 - load_text_directory
import os

def load_text_directory(directory):
    contents = []

    for filename in sorted(os.listdir(directory)):
        path = os.path.join(directory, filename)

        if filename.endswith(".txt") and os.path.isfile(path):
            contents.append(load_text_file(path))

    return contents

