def calculate_salary_stats(file_path):
    try:
        with open(file_path, 'r', encoding="utf-8") as salaries_file:
            total_salary = 0
            count = 0
            for line in salaries_file:
                part = line.strip().split(',')
                total_salary += float(part[1])
                count += 1
            average_salary = total_salary / count
        return total_salary, average_salary
    except FileNotFoundError:
        return (f'Missing file {file_path}.')
    except (ValueError, UnicodeDecodeError):
        return "Incorrect encoding or data format!"
    except ZeroDivisionError:
        return "Your file is empty!"