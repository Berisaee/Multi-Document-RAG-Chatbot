import os
import json
import pandas as pd
from langchain_core.documents import Document 


def load_csv(file_path):
    df = pd.read_csv(file_path)
    documents = []

    for i, row in df.iterrows():
        content = "\n".join([f"{col}: {row[col]}" for col in df.columns])
        documents.append(
            Document(
                page_content=content,
                metadata={"source": os.path.basename(file_path), "row": i}
            )
        )
    return documents

#Adding Excel files
def load_excel(file_path):
    excel_data = pd.read_excel(file_path, sheet_name=None)
    documents = []

    for sheet_name, df in excel_data.items():
        for i, row in df.iterrows():
            content = "\n".join([f"{col}: {row[col]}" for col in df.columns])
            documents.append(
                Document(
                    page_content=content,
                    metadata={
                        "source": os.path.basename(file_path),
                        "sheet": sheet_name,
                        "row": i
                    }
                )
            )
    return documents

#Adding Json files
def flatten_json(y, parent_key=''):
    items = []
    if isinstance(y, dict):
        for k, v in y.items():
            new_key = f"{parent_key}.{k}" if parent_key else k
            items.extend(flatten_json(v, new_key).items())
    elif isinstance(y, list):
        for i, v in enumerate(y):
            new_key = f"{parent_key}[{i}]"
            items.extend(flatten_json(v, new_key).items())
    else:
        items.append((parent_key, y))
    return dict(items)


def load_json(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    documents = []

    if isinstance(data, list):
        for i, item in enumerate(data):
            flat_item = flatten_json(item)
            content = "\n".join([f"{k}: {v}" for k, v in flat_item.items()])
            documents.append(
                Document(
                    page_content=content,
                    metadata={"source": os.path.basename(file_path), "record": i}
                )
            )
    elif isinstance(data, dict):
        flat_item = flatten_json(data)
        content = "\n".join([f"{k}: {v}" for k, v in flat_item.items()])
        documents.append(
            Document(
                page_content=content,
                metadata={"source": os.path.basename(file_path)}
            )
        )

    return documents

#Loading all documents from a folder
def load_documents_from_folder(folder_path):
    all_documents = []

    for file_name in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file_name)

        if file_name.endswith(".csv"):
            all_documents.extend(load_csv(file_path))

        elif file_name.endswith(".xlsx") or file_name.endswith(".xls"):
            all_documents.extend(load_excel(file_path))

        elif file_name.endswith(".json"):
            all_documents.extend(load_json(file_path))

    return all_documents

#Text files support 
def load_txt(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()

    return [
        Document(
            page_content=text,
            metadata={"source": os.path.basename(file_path)}
        )
    ]


def load_documents_from_folder(folder_path):
    all_documents = []

    for file_name in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file_name)

        if file_name.endswith(".csv"):
            all_documents.extend(load_csv(file_path))

        elif file_name.endswith(".xlsx") or file_name.endswith(".xls"):
            all_documents.extend(load_excel(file_path))

        elif file_name.endswith(".json"):
            all_documents.extend(load_json(file_path))

        elif file_name.endswith(".txt"):
            all_documents.extend(load_txt(file_path))

    return all_documents 