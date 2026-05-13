import argparse
from src.scheduler import run_scheduler


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Run without sending real emails"
    )

    args = parser.parse_args()

    run_scheduler(dry_run=args.dry_run)