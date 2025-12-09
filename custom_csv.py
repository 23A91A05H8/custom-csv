class CustomCsvReader:
    """
    Custom CSV Reader implemented as an iterator.
    """

    def __init__(self, file_path):
        self.file = open(file_path, "r", encoding="utf-8")

    def __iter__(self):
        return self

    def __next__(self):
        row = []
        field = ""
        in_quotes = False

        while True:
            char = self.file.read(1)

            if char == "":
                if field or row:
                    row.append(field)
                    return row
                self.file.close()
                raise StopIteration

            if char == '"':
                next_char = self.file.read(1)
                if in_quotes and next_char == '"':
                    field += '"'
                else:
                    in_quotes = not in_quotes
                    self.file.seek(self.file.tell() - 1)

            elif char == "," and not in_quotes:
                row.append(field)
                field = ""

            elif char == "\n" and not in_quotes:
                row.append(field)
                return row

            else:
                field += char


class CustomCsvWriter:
    """
    Custom CSV Writer.
    """

    def __init__(self, file_path):
        self.file = open(file_path, "w", encoding="utf-8", newline="")

    def write_row(self, row):
        processed = []
        for field in row:
            field = str(field)
            if "," in field or '"' in field or "\n" in field:
                field = field.replace('"', '""')
                field = f'"{field}"'
            processed.append(field)

        self.file.write(",".join(processed) + "\n")

    def write_all(self, rows):
        for row in rows:
            self.write_row(row)

    def close(self):
        self.file.close()
