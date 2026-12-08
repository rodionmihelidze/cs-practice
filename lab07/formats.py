import json

def csv_to_records(text: str) -> list[dict]:


    if not text.strip():
        return []

    lines = text.strip().splitlines()


    headers = [header.strip() for header in lines[0].split(",")]

    records = []

    for line in lines[1:]:
        if not line.strip():
            continue

        values = [value.strip() for value in line.split(",")]

        record = dict(zip(headers, values))
        records.append(record)

    return records


def parse_settings(lines: list[str]) -> dict:


    settings = {}
    current_list = None

    for line in lines:

        line = line.split("#", 1)[0].strip()

        if not line:
            continue


        if line.startswith("- "):
            if current_list is not None:
                value = line[2:].strip()
                settings[current_list].append(value)
            continue

        if ":" not in line:
            continue

        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()

        if value == "":
            settings[key] = []
            current_list = key
            continue

        current_list = None

        lower_value = value.lower()

        if lower_value in ("true", "yes"):
            value = True
        elif lower_value in ("false", "no"):
            value = False
        else:
            try:
                value = int(value)
            except ValueError:
                try:
                    value = float(value.replace(",", "."))
                except ValueError:
                    pass

        settings[key] = value

    return settings


def merge_by_key(
    rows: list[dict],
    extra: dict,
    key: str = "id"
) -> list[dict]:

    result = []

    for row in rows:
        key_value = row.get(key)
        additional_data = extra.get(key_value, {})
        merged = dict(additional_data)
        merged.update(row)

        result.append(merged)

    return result


def records_to_json(records: list[dict]) -> str:
    return json.dumps(
        records,
        ensure_ascii=False,
        indent=2,
        sort_keys=True
    )
