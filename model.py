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

# Step 3 - extract_text_from_html
from html.parser import HTMLParser


def extract_text_from_html(html):

    class TextExtractor(HTMLParser):

        def __init__(self):
            super().__init__(convert_charrefs=True)
            self.parts = []
            self.skip_tag = None

        def handle_starttag(self, tag, attrs):
            if tag in ("script", "style"):
                self.skip_tag = tag

        def handle_endtag(self, tag):
            if tag == self.skip_tag:
                self.skip_tag = None

        def handle_data(self, data):
            if self.skip_tag is None:
                self.parts.append(data)

    parser = TextExtractor()
    parser.feed(html)
    parser.close()

    return "".join(parser.parts)

