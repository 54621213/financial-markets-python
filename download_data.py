from pathlib import Path
import requests

URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10"
DEST = Path(__file__).resolve().parent / "data" / "raw" / "DGS10.csv"


def main():
    response = requests.get(URL, timeout=(20, 120))
    response.raise_for_status()
    data = response.content
    if b'DGS10' not in data.splitlines()[0]:
        raise ValueError('Unexpected FRED response')
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_bytes(data)
    print(DEST)


if __name__ == "__main__":
    main()
