"""UCI AIDS Clinical Trials Group Study 175 (id=890) 다운로드 후 data/aids_raw.csv로 저장."""
from pathlib import Path

from ucimlrepo import fetch_ucirepo

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "aids_raw.csv"


def main():
    d = fetch_ucirepo(id=890)
    df = d.data.features.join(d.data.targets)
    OUT.parent.mkdir(exist_ok=True)
    df.to_csv(OUT, index=False)

    print(f"저장: {OUT}")
    print(f"행 수: {df.shape[0]}, 열 수: {df.shape[1]}")
    print("열:", df.columns.tolist())
    print("\n정답(cid) 비율:")
    print(df["cid"].value_counts(normalize=True).round(3))
    print("\n결측값 합계:", int(df.isna().sum().sum()))


if __name__ == "__main__":
    main()
