import os
import sys
import re
from collections import Counter


def parse_arguments() -> tuple:
    if len(sys.argv) < 2 or len(sys.argv) > 3:
        print("Usage: python task3.py <log_file> [optional: error_level error|warning|info|debug]")
        sys.exit(1)

    log_file = sys.argv[1]
    if not os.path.isfile(log_file):
        print(f"Error: File '{log_file}' does not exist.")
        sys.exit(1)

    error_level = None
    if len(sys.argv) == 3:
        error_level = sys.argv[2].lower()
        if error_level not in ('error', 'warning', 'info', 'debug'):
            print("Error: Invalid error level. Choose from error, warning, info, debug.")
            sys.exit(1)

    return log_file, error_level


def parse_log_line(line: str) -> dict:
    pattern = r'(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) (\w+) (.+)'
    match = re.match(pattern, line)
    if match:
        return {
            "timestamp": match.group(1),
            "log_level": match.group(2),
            "message": match.group(3)
        }

    raise ValueError(f"Log line does not match expected format: {line}")


def load_logs(file_path: str) -> list:
    logs = []
    with open(file_path, 'r') as file:
        for line in file:
            parsed_line = parse_log_line(line.strip())
            if parsed_line:
                logs.append(parsed_line)
    return logs


def filter_logs_by_level(logs: list, level: str) -> list:
    return [log for log in logs if log['log_level'].lower() == level]


def count_logs_by_level(logs: list) -> dict:
    return dict(Counter(log['log_level'].lower() for log in logs))


def pretty_print_log_counts(logs: list):
    log_counts = count_logs_by_level(logs)
    print('Рівень логування | Кількість')
    print('-' * 30)
    for level, count in log_counts.items():
        print(f"{level.capitalize():<16} | {count}")


def pretty_print_logs(logs: list, level: str | None = None):
    if not level:
        return

    logs = filter_logs_by_level(logs, level)
    print()
    for log in logs:
        print(f"{log['timestamp']} {log['log_level'].upper()}: {log['message']}")


def main():
  log_file, error_level = parse_arguments()

  try:
      logs = load_logs(log_file)
  except ValueError as e:
      print(f"Error loading logs: {e}")
      return

  pretty_print_log_counts(logs)
  pretty_print_logs(logs, error_level)


if __name__ == "__main__":
    main()
