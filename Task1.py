def total_salary(path: str):
    total = 0
    count = 0

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                if not line.strip():
                    continue
                _, salary = line.strip().split(",")
                total += int(salary)
                count += 1

        average = total / count if count else 0
        return total, average

    except FileNotFoundError:
        print("File not found!")
        return 0, 0
    except Exception as e:
        print(f"Error occured: {e}")
        return 0, 0


if __name__ == "__main__":
    total, average = total_salary("salary_file.txt")
    print(f"Total salary: {total}, Average: {average}")