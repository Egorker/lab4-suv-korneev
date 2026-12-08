from argparse import ArgumentParser

def summarize(minutes):
    total = sum(minutes)
    hours, remainder = divmod(total, 60)
    return (
        f"Sessions: {len(minutes)}\n"
        f"Total: {hours} h {remainder} min\n"
        f"Average: {total / len(minutes):.1f} min"
    )

def main():
    parser = ArgumentParser(description="Summarize study-session lengths.")
    parser.add_argument("minutes", type=int, nargs="+", help="Session lengths in minutes")
    args = parser.parse_args()
    if any(value <= 0 for value in args.minutes):
        parser.error("session lengths must be positive")
    print(summarize(args.minutes))

if __name__ == "__main__":
    main()
