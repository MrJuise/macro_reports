# Macro Reports (Average GDP)

Небольшой CLI-скрипт для обработки макроэкономических CSV-файлов и вывода отчёта в консоль.
Реализован отчёт `average-gdp`: среднее значение ВВП (gdp) по странам по всем переданным файлам, сортировка по убыванию.

## Установка

```bash
  pip install -r requirements.txt
```

## Запуск

```bash
  python main.py -f data1.csv data2.csv -r average-gdp
```
## Тесты

```bash
  pytest -q
```




