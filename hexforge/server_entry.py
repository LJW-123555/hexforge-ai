"""Console-script wrapper for the Flask API server."""

import runpy


def main() -> None:
    runpy.run_module("hexforge.server", run_name="__main__", alter_sys=True)


if __name__ == "__main__":
    main()
