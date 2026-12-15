# Friday-deploy pain, compressed into a single line.
LINE_START = "Deploying on Friday is just scheduling your weekend "
LINE_END = "with the incident channel."

if __name__ == "__main__":
    import pathlib

    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE_START + LINE_END, encoding="utf-8")
