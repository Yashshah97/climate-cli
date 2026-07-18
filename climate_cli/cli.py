"""
Climate command-line tool.

Command-line interface entry point and subcommand definitions.
"""

import argparse
from datetime import date

def create_parser():
    """Create the main parser."""
    parser = argparse.ArgumentParser(description='Climate CLI')
    subparsers = parser.add_subparsers(dest='subcommand')

    # Create temperature subparser
    temp_parser = subparsers.add_parser('temp', help='Temperature data')
    temp_parser.add_argument('--start-date', type=date.fromisoformat, default=date.today(), help='Start date (YYYY-MM-DD)')
    temp_parser.add_argument('--end-date', type=date.fromisoformat, default=date.today(), help='End date (YYYY-MM-DD)')

    # Create co2 subparser
    co2_parser = subparsers.add_parser('co2', help='CO2 data')
    co2_parser.add_argument('--start-date', type=date.fromisoformat, default=date.today(), help='Start date (YYYY-MM-DD)')
    co2_parser.add_argument('--end-date', type=date.fromisoformat, default=date.today(), help='End date (YYYY-MM-DD)')

    return parser

def main():
    """Entry point for the CLI."""
    parser = create_parser()
    args = parser.parse_args()

    if args.subcommand == 'temp':
        print('Temperature data for {} to {}'.format(args.start_date, args.end_date))
    elif args.subcommand == 'co2':
        print('CO2 data for {} to {}'.format(args.start_date, args.end_date))

if __name__ == '__main__':
    main()
