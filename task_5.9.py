last_names = ["Петрова", "Сидроров"]

for last_name in last_names:
    if last_name.startswith("П") and last_name.endswith("а"):
        print(last_name)

    if last_name[:1] == "П" and last_name[-1:] == "а":
        print(last_name)