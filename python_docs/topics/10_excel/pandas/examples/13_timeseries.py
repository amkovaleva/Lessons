"""Пример 13. Временные ряды: resample, rolling, shift, diff.

Что показывает:
  - to_datetime и .dt-аксессоры;
  - группировку по месяцу через dt.to_period;
  - resample по неделям и месяцам;
  - скользящее среднее rolling, expanding и ewm;
  - shift, diff, pct_change;
  - выбор диапазона дат через частичные строки;
  - сезонность по дню недели.

Нужен файл: data/sales.xlsx (лист «Продажи_по_дням»).

Запуск:
    python 13_timeseries.py
"""
import pandas as pd

from common import DATA

daily = pd.read_excel(DATA / "sales.xlsx", sheet_name="Продажи_по_дням")
daily["Дата"] = pd.to_datetime(daily["Дата"])
daily = daily.sort_values("Дата").set_index("Дата")

# ---------------------------------------------------------------- обзор
print("Диапазон дат:", daily.index.min().date(), "—", daily.index.max().date())
print("Дней:", len(daily))
print(daily.head())
print()

# ---------------------------------------------------------------- resample
# resample пересчитывает ряд с другой частотой: D -> W -> MS (начало месяца).
weekly = daily["Выручка"].resample("W").sum()
print("Выручка по неделям:")
print(weekly.head(6))
print()

monthly = daily.resample("MS").agg({
    "Выручка": "sum",
    "Заказов": "sum",
})
monthly["Дней"] = daily["Выручка"].resample("MS").count()
print("По месяцам:")
print(monthly)
print()

# ---------------------------------------------------------------- период
# dt.to_period("M") — удобная метка месяца без привязки к последнему дню.
by_month = daily.groupby(daily.index.to_period("M"))["Выручка"].sum()
print("Через dt.to_period:")
print(by_month)
print()

# ---------------------------------------------------------------- rolling
# Скользящее среднее сглаживает колебания.
daily["MA_7"] = daily["Выручка"].rolling(window=7).mean()
print("Скользящее среднее за 7 дней:")
print(daily[["Выручка", "MA_7"]].head(10).round(1))
print()

# min_periods позволяет считать на первых строках, когда окно ещё неполное.
daily["MA_7_soft"] = daily["Выручка"].rolling(window=7, min_periods=1).mean()
print("С min_periods=1 первые значения не NaN:")
print(daily[["Выручка", "MA_7_soft"]].head(4).round(1))
print()

# rolling с несколькими агрегациями.
print("Максимум и минимум за 7 дней:")
print(
    daily["Выручка"]
    .rolling(7)
    .agg(["min", "max", "mean"])
    .head(9)
    .round(1)
)
print()

# ---------------------------------------------------------------- shift / diff
# shift сдвигает ряд: сравнение «сегодня vs вчера».
daily["Вчера"] = daily["Выручка"].shift(1)
daily["Изменение"] = daily["Выручка"].diff()
daily["Рост_%"] = (daily["Выручка"].pct_change() * 100).round(1)
print("День к предыдущему:")
print(daily[["Выручка", "Вчера", "Изменение", "Рост_%"]].head(6))
print()

print("Средний дневной рост: {:.1f} %".format(daily["Рост_%"].mean()))
print()

# ---------------------------------------------------------------- сезонность
# День недели — частая причина «странных» колебаний.
daily["День_недели"] = daily.index.day_name()
by_weekday = daily.groupby("День_недели")["Выручка"].mean().round(0)
print("Средняя выручка по дням недели:")
print(by_weekday)
print()

# ---------------------------------------------------------------- expanding / ewm
# expanding — «накопительное» окно от начала ряда.
daily["Среднее_с_начала"] = daily["Выручка"].expanding().mean()
print("Накопительное среднее:")
print(daily[["Выручка", "Среднее_с_начала"]].head(5).round(1))
print()

# ewm — экспоненциальное сглаживание, реагирует на свежие данные сильнее.
daily["EWM_0.2"] = daily["Выручка"].ewm(alpha=0.2).mean()
print("Экспоненциальное сглаживание:")
print(daily[["Выручка", "EWM_0.2"]].head(6).round(1))
print()

# ---------------------------------------------------------------- выбор по дате
# По индексу-дате можно обращаться как к обычному loc, с частичными строками.
print("Только январь:", len(daily.loc["2026-01"]), "дней")
print("Первая неделя февраля:")
print(daily.loc["2026-02-01":"2026-02-07", ["Выручка"]].T.round(0))
print()

# between_time / at_time полезны, если индекс — время с часами.
# Здесь индекс — даты, поэтому просто покажем фильтр по дню недели.
print("Только понедельники:")
mondays = daily.loc[daily.index.day_name() == "Monday", "Выручка"]
print(mondays.head(4).to_dict())
print()

# ---------------------------------------------------------------- ресемплинг с пропусками
# Если в ряду есть пропущенные даты, resample их корректно обработает.
gappy = pd.Series(
    [100, 120, 90, 140],
    index=pd.to_datetime(["2026-01-01", "2026-01-02", "2026-01-05", "2026-01-09"]),
)
print("Ряд с пропущенными датами:")
print(gappy)
print()
print("resample('D').sum() заполняет пропуски нулями:")
print(gappy.resample("D").sum())
