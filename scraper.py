import requests
import pandas as pd
from config import BASE_URL, INPUT_FILE, OUTPUT_FILE, REQUEST_TIMEOUT, MAX_IDS


def load_document_ids(file_path):
    """
    Load document IDs from Excel.
    Automatically detects the column containing 'document'.
    """

    df = pd.read_excel(file_path)

    possible_columns = [
        col for col in df.columns
        if "document" in col.lower()
    ]

    if not possible_columns:
        raise ValueError("No column containing 'document' found in Excel file.")

    column_name = possible_columns[0]

    print(f"Using column: {column_name}")

    document_ids = (
        df[column_name]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )

    return document_ids[:MAX_IDS]


def fetch_data(document_id):
    """
    Fetch records from NYC Open Data API.
    """

    params = {"document_id": document_id}

    response = requests.get(
        BASE_URL,
        params=params,
        timeout=REQUEST_TIMEOUT
    )

    response.raise_for_status()

    return response.json()


def parse_records(records):
    """
    Convert raw API response into structured rows.
    """

    parsed = []

    for r in records:
        parsed.append({
            "document_id": r.get("document_id"),
            "party_type": r.get("party_type"),
            "name": r.get("name"),
            "address": f"{r.get('address_1', '')}, "
                       f"{r.get('city', '')}, "
                       f"{r.get('state', '')} "
                       f"{r.get('zip', '')}"
        })

    return parsed


def main():

    document_ids = load_document_ids(INPUT_FILE)

    print(f"Loaded {len(document_ids)} document IDs.")
    print("Starting scraping...\n")

    all_rows = []
    skipped = 0

    for doc_id in document_ids:

        try:
            records = fetch_data(doc_id)

            if not records:
                skipped += 1
                continue

            parsed = parse_records(records)
            all_rows.extend(parsed)

            print(f"✓ {doc_id} -> {len(parsed)} records")

        except Exception as e:
            print(f"Error processing {doc_id}: {e}")

    print(f"\nSkipped empty IDs: {skipped}")

    if not all_rows:
        print("No data collected. Try increasing MAX_IDS.")
        return

    df = pd.DataFrame(all_rows)
    df.to_csv(OUTPUT_FILE, index=False)

    print("\nDone.")
    print(f"Saved {len(df)} rows to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()