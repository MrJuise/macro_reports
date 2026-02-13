import argparse
import csv
from tabulate import tabulate

parser = argparse.ArgumentParser()

parser.add_argument('-f', '--files', type=str,
                    nargs='+', help='Путь до файла (с расширением)', required=True)

parser.add_argument('-r', '--report', required=True,
                    choices=['average-gdp'], help='Название отчета')


def read_rows(files):
    rows: list[dict] = []
    for file in files:
        with open(file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                rows.append(row)
    return rows


def build_average_gdp(rows):
    sum_by = {}
    cnt_by = {}
    for row in rows:
        country = row['country']
        gdp = float(row['gdp'])

        if country not in cnt_by:
            cnt_by[country] = 1
            sum_by[country] = gdp
        else:
            cnt_by[country] += 1
            sum_by[country] += gdp

    result = {}
    for country in sum_by:
        avg = sum_by[country] / cnt_by[country]
        result[country] = round(avg, 2)

    return sorted(result.items(), key=lambda x: x[1], reverse=True)


def main():
    args = parser.parse_args()
    rows = read_rows(args.files)
    # if args.report == 'average-gdp':
    sorted_rows = build_average_gdp(rows)

    print(tabulate(sorted_rows, headers=['country', 'gdp'], tablefmt='grid', floatfmt='.2f'))


if __name__ == '__main__':
    main()
