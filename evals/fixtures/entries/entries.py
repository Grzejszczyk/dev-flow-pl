def add_code(entries, raw):
    code = raw.strip()
    if not code:
        return "empty"
    if code in entries:
        return "duplicate"
    entries.append(code)
    return "saved"


def submit(entries, code):
    return add_code(entries, code)


def import_codes(entries, codes):
    return [add_code(entries, code) for code in codes]
