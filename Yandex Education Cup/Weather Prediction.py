'''
При предсказании погоды используют средние многолетние данные о температуре в этот день в прошлые годы.
На основе таких данных проверьте две гипотезы:
1. Предсказать температуру можно по среднему значению за прошлые 20 лет с точностью 0,5 градуса;
2. Поскольку происходит (но это не точно) глобальное изменение климата, предсказание на основе среднего за последние
три года с точностью 1 градус будет чаще совпадать с реальным значением, чем на основе среднего за 20 лет.

В файле "weather.csv" находятся данные о температурах в течение одного месяца, но в разные годы (всего за 21 прошлый год)
в таблице без заголовков вида (разделители - символ табуляции):
в первом столбце - год, в каждом последующем температура в первый день месяца, во второй, в третий и так далее до 30-го.

Напишите программу, которая для каждой даты последнего (самого большого) года рассчитает и запишет в файл:
1. Измеренное значение температуры в этот день (перенесите из исходного файла);
2. Среднее за 20 лет (все без учёта последнего) с округлением до десятых;
3. Попадает ли измеренное значение в диапазон среднее за 20 лет ± 0,5 (да - 1, нет - 0);
4. Среднее за последние 3 года, округлённое до десятых;
5. Попадает ли измеренное значение в диапазон среднее за 3 года ± 1 (да - 1, нет - 0).

Ваше решение должно сохранить результат в файл result.csv с заголовками (разделитель - запятая):
"measure, avg20, result20, avg3, result3"
'''

import csv

input_file = "weather.csv"
output_file = "result.csv"

data = []

with open(input_file, encoding="UTF-8") as f:
    for line in f:
        if not line.strip():
            continue
        row = [float(x.replace(',', '.')) for x in line.strip().split("\t")]
        data.append(row)

last_year_row = data[-1]
historical_data = data[:-1]  # Все годы, кроме последнего

num_days = len(last_year_row) - 1  # Количество дней в месяце (количество столбцов минус 1, так как первый - год)

results = []
# Проходимся по каждому дню месяца
for day_index in range(1, num_days + 1):
    measure = last_year_row[day_index]  # Измеренное значение в последнем году
    temps_20_years = [row[day_index] for row in historical_data[:20]]  # Берём первые 20 температур за этот день

    # Расчет среднего за 20 лет
    avg20_val = sum(temps_20_years) / len(temps_20_years)
    avg20_rounded = round(avg20_val, 1)

    # Проверка гипотезы 1
    if abs(measure - avg20_rounded) <= 0.5 + 1e-9:
        result20 = 1
    else:
        result20 = 0

    temps_3_years = [row[day_index] for row in historical_data[-3:]]  # Температуры за последние 3 года

    # Расчет среднего за 3 года
    avg3_val = sum(temps_3_years) / len(temps_3_years)
    avg3_rounded = round(avg3_val, 1)

    # Проверка гипотезы 2
    if abs(measure - avg3_rounded) <= 1.0 + 1e-9:
        result3 = 1
    else:
        result3 = 0

    results.append({
        "measure": measure,
        "avg20": avg20_rounded,
        "result20": result20,
        "avg3": avg3_rounded,
        "result3": result3
    })

with open(output_file, "w", newline="", encoding="UTF-8") as f:
    fieldnames = ["measure", "avg20", "result20", "avg3", "result3"]
    writer = csv.DictWriter(f, fieldnames=fieldnames)

    writer.writeheader()
    for row in results:
        writer.writerow(row)
