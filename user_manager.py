import csv

def read_users(file_path):
    users = []

    with open(file_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(
            f,
            fieldnames=["username", "role", "active"]
        )
        next(reader)  # saltar cabecera

        for row in reader:
            users.append(row)

    return users


def assign_permissions(user):
    if user["active"] != "yes":
        return []

    role = user["role"]

    if role == "admin":
        return ["read", "write", "delete"]
    elif role == "user":
        return ["read", "write"]
    elif role == "guest":
        return ["read"]
    else:
        return []


if __name__ == "__main__":
    users = read_users("users.csv")

    for user in users:
        user["permissions"] = assign_permissions(user)

    print(users)


with open("output.txt", "w", encoding="utf-8") as f:
    f.write(str(users))

