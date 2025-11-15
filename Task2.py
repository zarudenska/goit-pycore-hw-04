def get_cats_info(path: str):
    cats = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                if not line.strip():
                    continue
                cat_id, name, age = line.strip().split(",")
                cats.append({
                    "id": cat_id,
                    "name": name,
                    "age": age
                })

        return cats

    except FileNotFoundError:
        print("File not found!")
        return []
    except Exception as e:
        print(f"Error: {e}")
        return []


if __name__ == "__main__":
    info = get_cats_info("cats_file.txt")
    print(info)
