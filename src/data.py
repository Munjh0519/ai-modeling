"""데이터 불러오기와 Train / Valid / Test 분할 (60 / 20 / 20, 층화)."""
import pandas as pd
from sklearn.model_selection import train_test_split

from config import DATA_DIR, FEATURES, RANDOM_STATE, RAW_CSV, TARGET


def load_raw() -> pd.DataFrame:
    return pd.read_csv(RAW_CSV)


def split_and_save(df: pd.DataFrame):
    train, temp = train_test_split(
        df, test_size=0.4, stratify=df[TARGET], random_state=RANDOM_STATE
    )
    valid, test = train_test_split(
        temp, test_size=0.5, stratify=temp[TARGET], random_state=RANDOM_STATE
    )
    for name, part in [("train", train), ("valid", valid), ("test", test)]:
        part.to_csv(DATA_DIR / f"{name}.csv", index=False)
    return train, valid, test


def load_split(name: str):
    """name: 'train' | 'valid' | 'test'. (X, y) 반환."""
    df = pd.read_csv(DATA_DIR / f"{name}.csv")
    return df[FEATURES], df[TARGET]
