'''
Скриптон готовит раздел "Экипаж" для информационного портала миссии к комете 3I/Atlas.
Каждый член экипажа имеет профиль с дополнительными данными. Данные хранятся в csv файле.
Необходимо представить данные о каждом члене экипажа в виде карточки в виде таблицы: в первом столбце наименование
характеристики, во втором столбце - значение. Наименования характеристик должны быть выделены полужирным начертанием шрифта.
Заканчиваются данные профиля линией-разделителем ("<hr>").

Перед карточками на листе должна быть оформлена таблица с данными о численности экипажа в каждом из отрядов
(заголовки таблицы - "group", "quantity" - отряд, количество). После таблицы также должна быть линия-разделитель ("<hr>").

Напишите программу, которая прочитает из "csv-файла" данные и оформит их в виде "html-файла" "table.html" с параметрами:
1. имя ("name");
2. должность ("position");
3. контактные данные ("contacts") (представляются в виде списка "<ul>" - телефон, e-mail), e-mail должен являться
активной ссылкой, позволяющей отправить письмо адресату;
4. отряд (group).

Формат ввода:
В файле "data.csv" (разделители - точка с запятой) содержатся сведения об инопланетянах с заголовками:
"name;position;phone;e-mail;group"
"имя;должность;телефон;e-mail;отряд"

Формат вывода:
Программа должна генерировать карточки с данными экипажа и сохранять их в файле
"table.html" с структурой, обозначенной выше.
'''

import csv
from collections import defaultdict

crew_data = []
group_counts = defaultdict(int)

with open("data.csv", encoding="UTF-8") as f:
    reader = csv.DictReader(f, delimiter=";")

    for row in reader:
        name = row["name"].strip()
        position = row["position"].strip()
        phone = row["phone"].strip()
        email = row["e-mail"].strip()
        group = row["group"].strip()

        group_counts[group] += 1

        crew_data.append({
            "name": name,
            "position": position,
            "phone": phone,
            "email": email,
            "group": group
        })

html_content = """<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>Экипаж миссии 3I/Atlas</title>
    <style>
        body { 
            font-family: monospace;
            padding: 20px; 
            background-color: #fff;
        }
        table { 
            border-collapse: collapse; 
            margin-bottom: 20px; 
            width: auto;
            border: 1px solid black;
        }
        th, td { 
            border: 1px solid black;
            padding: 5px 10px; 
            text-align: center;
        }
        th { 
            background-color: #f0f0f0; 
            font-weight: bold;
        }
        .crew-card { 
            margin-bottom: 20px; 
            width: auto;
        }
        .bold-text { 
            font-weight: bold; 
        }
        hr { 
            border: 0; 
            border-top: 1px solid black; 
            margin: 20px 0; 
        }
        ul {
            text-align: left;
            padding-left: 20px;
            margin: 0;
        }
        li {
            list-style-type: disc;
        }
    </style>
</head>
<body>
"""
html_content += "<h2>Численность экипажа по отрядам</h2>\n"
html_content += "<table>\n<thead>\n<tr><th>group</th><th>quantity</th></tr>\n</thead>\n<tbody>\n"

sorted_groups = sorted(group_counts.items(), key=lambda x: x[0])

for group, count in sorted_groups:
    html_content += f"<tr><td>{group}</td><td>{count}</td></tr>\n"

html_content += "</tbody>\n</table>\n<hr>\n"

html_content += "<h2>Профили членов экипажа</h2>\n"

for member in crew_data:
    html_content += "<div class=\"crew-card\">\n"
    html_content += "<table>\n"

    html_content += f"<tr><td class=\"bold-text\">name</td><td>{member['name']}</td></tr>\n"
    html_content += f"<tr><td class=\"bold-text\">position</td><td>{member['position']}</td></tr>\n"

    html_content += "<tr>\n"
    html_content += f"<td class=\"bold-text\">contacts</td>\n"
    html_content += "<td>\n<ul>\n"
    html_content += f"<li>{member['phone']}</li>\n"
    html_content += f"<li><a href=\"mailto:{member['email']}\">{member['email']}</a></li>\n"
    html_content += "</ul>\n</td>\n"
    html_content += "</tr>\n"

    html_content += f"<tr><td class=\"bold-text\">group</td><td>{member['group']}</td></tr>\n"

    html_content += "</table>\n"
    html_content += "</div>\n"
    html_content += "<hr>\n"

html_content += "\n</body>\n</html>"

with open("table.html", "w", encoding="UTF-8") as f:
    f.write(html_content)
