# def calculate_salary_stats(file_path):
#     try:
#         with open(file_path, 'r', encoding="utf-8") as salaries_file:
#             total_salary = 0
#             count = 0
#             for line in salaries_file:
#                 part = line.strip().split(',')
#                 total_salary += float(part[1])
#                 count += 1
#             average_salary = total_salary / count
#         return total_salary, average_salary
#     except FileNotFoundError:
#         return (f'Missing file {file_path}.')
#     except (ValueError, UnicodeDecodeError):
#         return "Incorrect encoding or data format!"
#     except ZeroDivisionError:
#         return "Your file is empty!"

# Task2
def get_cats_info(path):
    try:
        with open(path, 'r', encoding="utf-8") as cats_info:
            cat_info = []
            for cat in cats_info:
                cat_line_info = cat.strip().split(',')
                cat_id, name, age = cat_line_info
                cat_info.append({"id": cat_id, "name": name, "age": age})
        return cat_info
    except (FileNotFoundError, ValueError, UnicodeDecodeError):
        return []