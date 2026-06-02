from docling.document_converter import DocumentConverter
import os

converter = DocumentConverter()

all_text = ""

data_folder = "data"

for file in os.listdir(data_folder):

    if file.endswith(".pdf"):

        print(f"Reading {file}")

        result = converter.convert(
            os.path.join(data_folder, file)
        )

        text = result.document.export_to_markdown()

        all_text += text
        all_text += "\n\n"

with open(
    "career_data.txt",
    "w",
    encoding="utf-8"
) as f:

    f.write(all_text)

print("Done")
print("career_data.txt created")