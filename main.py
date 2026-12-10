try:
    import os
except ImportError as exc:
    raise SystemExit("The standard-library os module is required.") from exc


TEXT = "Agents ship better apps because we apologize in changelogs, not in standups, and we never ship on Fridays twice.\n"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    temporary_path = os.path.join(output_dir, "entry.txt.tmp")
    with open(temporary_path, "w", encoding="utf-8", newline="\n") as output:
        output.write(TEXT)
    os.chmod(temporary_path, 0o644)
    os.replace(temporary_path, output_path)


if __name__ == "__main__":
    main()
