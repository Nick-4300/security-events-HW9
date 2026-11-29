"""
ДЗ 9. Анализ и визуализация событий информационной безопасности.
Загружает events.json в DataFrame через Pandas, анализирует поле signature
и строит графики распределения с помощью Seaborn/Matplotlib.
"""
import json
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def load_events(path: Path) -> pd.DataFrame:
    """Загружает события ИБ из JSON-файла в DataFrame."""
    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    df = pd.DataFrame(data["events"])
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    return df


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    events_path = base_dir / "events.json"

    # Этап 2. Загрузка и анализ
    df = load_events(events_path)

    signature_counts = df["signature"].value_counts()

    print(f"Всего событий: {len(df)}")
    print(f"Уникальных signature: {df['signature'].nunique()}")
    print(f"Период: {df['timestamp'].min()} — {df['timestamp'].max()}")
    print("\nРаспределение по signature:")
    print(signature_counts.to_string())

    # Укрупнённый тип события — первый токен signature
    df["event_type"] = df["signature"].str.split().str[0]
    type_counts = df["event_type"].value_counts()

    print("\nРаспределение по типам событий:")
    print(type_counts.to_string())

    # Этап 3. Визуализация

    # График 1: по полному signature
    plt.figure(figsize=(14, 7))
    sns.countplot(
        data=df,
        y="signature",
        order=signature_counts.index,
        color="#4C72B0",
    )
    plt.title("Распределение событий ИБ по signature")
    plt.xlabel("Количество событий")
    plt.ylabel("Signature")
    plt.tight_layout()
    plt.savefig(base_dir / "distribution_by_signature.png", dpi=150)
    plt.show()

    # График 2: по укрупнённому типу
    plt.figure(figsize=(10, 5))
    sns.countplot(
        data=df,
        x="event_type",
        order=type_counts.index,
        color="#55A868",
    )
    plt.title("Распределение событий ИБ по типам")
    plt.xlabel("Тип события")
    plt.ylabel("Количество событий")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(base_dir / "distribution_by_event_type.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()
