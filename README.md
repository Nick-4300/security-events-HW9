# ДЗ 9. Анализ и визуализация событий информационной безопасности


## Функции реализованные в проекте:

1. Загрузка событий ИБ из `events.json` в `pandas.DataFrame`.
2. Анализ распределения событий по полю `signature`
   и по укрупнённому типу события (первый токен `signature`).
3. Построение графикоф распределения с помощью Seaborn/Matplotlib.

## Требования

- Python 3.9+
- Библиотеки: `pandas`, `matplotlib`, `seaborn`

Установка:

```bash
pip install -r requirements.txt
```

## Запуск

```bash
python analyze_events.py
```

После запуска:

- в консоль выводятся сводки `value_counts()` по `signature` и по типу события;
- в папке проекта сохраняются два графика:
  - `distribution_by_signature.png`
  - `distribution_by_event_type.png`;
- окна с графиками открываются через `plt.show()`.

## Результат анализа (для приложенного `events.json`)

- Всего событий: **100**
- Уникальных `signature`: **9**

Распределение по типам событий:

| Тип                  | Кол-во |
|----------------------|--------|
| EXPLOIT              | 44     |
| MALWARE-CNC          | 23     |
| NETBIOS              | 22     |
| INDICATOR-COMPROMISE | 11     |

## Структура проекта

```
.
├── analyze_events.py
├── events.json
├── requirements.txt
├── README.md
└── .gitignore
```

## Автор

Демяник Николай, Домашнее задание 9.
