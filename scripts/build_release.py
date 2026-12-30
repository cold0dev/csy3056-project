from pathlib import Path
import shutil
import tempfile
import zipapp

ROOT_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT_DIR / "src"
OUTPUT_FILE = ROOT_DIR / "dist" / "app.pyz"
INTERPRETER = "/usr/bin/env python3"
MAIN_ENTRYPOINT = "src.app:start_server"


def build_release(
    output_file: Path = OUTPUT_FILE,
    interpreter: str = INTERPRETER,
    main: str = MAIN_ENTRYPOINT,
) -> Path:
    output_file.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp_dir:
        staging_dir = Path(tmp_dir)
        shutil.copytree(
            SRC_DIR,
            staging_dir / "src",
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "*.pyo"),
        )
        zipapp.create_archive(
            staging_dir,
            target=output_file,
            interpreter=interpreter,
            main=main,
            compressed=True,
        )

    return output_file


if __name__ == "__main__":
    artifact = build_release()
    print(f"Built {artifact}")
