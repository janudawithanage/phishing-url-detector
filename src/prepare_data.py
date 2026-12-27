from pathlib import Path

import pandas as pd
from sklearn.model_selection import GroupShuffleSplit
from ucimlrepo import fetch_ucirepo

from features import get_domain

DATA_DIR = Path("data")


def load_data() -> pd.DataFrame:
    raw = fetch_ucirepo(id=967).data.original
    df = raw[["URL", "label"]].rename(columns={"URL": "url"})
    df = df.drop_duplicates("url").reset_index(drop=True)
    # Original label: 0 = phishing. Flip it so 1 = phishing.
    df["is_phishing"] = (df["label"] == 0).astype(int)
    df["domain"] = df["url"].map(get_domain)
    return df[["url", "domain", "is_phishing"]]


def split_by_domain(df: pd.DataFrame):
    splitter = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
    train_idx, test_idx = next(splitter.split(df, groups=df["domain"]))
    return df.iloc[train_idx], df.iloc[test_idx]


def main() -> None:
    train, test = split_by_domain(load_data())
    assert set(train["domain"]).isdisjoint(test["domain"])

    DATA_DIR.mkdir(exist_ok=True)
    train.to_csv(DATA_DIR / "train.csv", index=False)
    test.to_csv(DATA_DIR / "test.csv", index=False)

    for name, part in [("train", train), ("test", test)]:
        print(name, "rows:", len(part), "phishing rate:", part["is_phishing"].mean())

    # Shortcut check, on training data only
    print(train.groupby("is_phishing")["url"].agg(
        https=lambda s: s.str.startswith("https://").mean(),
        www=lambda s: s.str.contains("://www.", regex=False).mean(),
    ))


if __name__ == "__main__":
    main()