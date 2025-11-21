# file_project.py

# Чтение файла
with open("input.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

# Перевод в верхний регистр
lines_upper = [line.upper() for line in lines]

# Сохранение в новый файл
with open("output_upper.txt", "w", encoding="utf-8") as f:
    f.writelines(lines_upper)

# Подсчет количества строк
line_count = len(lines)
with open("line_count.txt", "w", encoding="utf-8") as f:
    f.write(f"Количество строк: {line_count}\n")

# Фильтрация строк, содержащих "ВТОРАЯ"
filtered_lines = [line for line in lines if "ВТОРАЯ" in line.upper()]
with open("filtered.txt", "w", encoding="utf-8") as f:
    f.writelines(filtered_lines)

print("Готово!")
