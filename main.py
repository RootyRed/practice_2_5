from pathlib import Path


# Название организации
organization_name = "ИП GETMAN.us"

# Информация об организации
organization_info = """
ИП GETMAN.us — организация, занимающаяся разработкой,
внедрением и сопровождением информационных технологий,
а также автоматизацией рабочих процессов.
"""

# Основной шрифт
official_font = "Open Sans"

# Дополнительные варианты шрифтов
alternative_fonts = [
    "Calibri",
    "Verdana",
    "Tahoma",
    "Georgia",
    "Trebuchet MS"
]


# HTML-код страницы
html = f"""<!DOCTYPE html>
<html lang="ru">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>{organization_name}</title>

    <style>
        body {{
            margin: 0;
            padding: 0;
            background-color: #f4f6f8;
            color: #222;
            font-family: "{official_font}", Arial, sans-serif;
        }}

        .container {{
            max-width: 900px;
            margin: 50px auto;
            padding: 40px;
            background-color: white;
            border-radius: 12px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
        }}

        h1 {{
            text-align: center;
            margin-bottom: 30px;
        }}

        h2 {{
            margin-top: 30px;
        }}

        p {{
            font-size: 18px;
            line-height: 1.6;
        }}

        .fonts {{
            margin-top: 20px;
            padding: 20px;
            background-color: #f0f2f5;
            border-radius: 8px;
        }}

        .fonts li {{
            margin-bottom: 8px;
        }}

        footer {{
            margin-top: 35px;
            text-align: center;
            color: #666;
        }}
    </style>
</head>

<body>

    <div class="container">

        <h1>{organization_name}</h1>

        <h2>Информация об организации</h2>

        <p>
            {organization_info}
        </p>

        <h2>Официальный шрифт</h2>

        <p>
            Основной шрифт страницы:
            <strong>{official_font}</strong>.
        </p>

        <div class="fonts">

            <h2>Дополнительные варианты шрифтов</h2>

            <ol>
               <div class="font-example" style="font-family: Calibri;">
    1. Calibri — пример текста
</div>

<div class="font-example" style="font-family: Verdana;">
    2. Verdana — пример текста
</div>

<div class="font-example" style="font-family: Tahoma;">
    3. Tahoma — пример текста
</div>

<div class="font-example" style="font-family: Georgia;">
    4. Georgia — пример текста
</div>

<div class="font-example" style="font-family: 'Trebuchet MS';">
    5. Trebuchet MS — пример текста
</div>
            </ol>

        </div>

        <footer>
            Практическое задание 2.5
        </footer>

    </div>

</body>

</html>
"""


# Создание HTML-файла
output_file = Path("organization.html")

output_file.write_text(
    html,
    encoding="utf-8"
)

print(
    f"HTML-страница успешно создана: "
    f"{output_file.resolve()}"
)