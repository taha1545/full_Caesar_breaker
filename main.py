import argparse
from typing import Optional
from caesar import encrypt, decrypt
from breaker import brute_force


def read_input(file: Optional[str], text: Optional[str]) -> str:
    if file:
        with open(file, "r", encoding="utf8") as f:
            return f.read().strip()
    if text:
        return text.strip()
    raise ValueError("You must provide text with --text or a file with --file.")


def main():
    #
    parser = argparse.ArgumentParser(description="Caesar Cipher Toolkit")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--encrypt", action="store_true", help="Encrypt text using Caesar cipher")
    group.add_argument("--decrypt", action="store_true", help="Decrypt text using Caesar cipher")
    group.add_argument("--break", dest="do_break", action="store_true", help="Brute-force Caesar cipher")

    parser.add_argument("--key", type=int, help="Key for encryption/decryption (0–25)")
    parser.add_argument("--text", type=str, help="Direct text input")
    parser.add_argument("--file", type=str, help="Path to text file")
    parser.add_argument("--strategy", choices=["word", "ngram", "mixed"], default="word",
                        help="Strategy for breaking (default: word)")
    parser.add_argument("--threshold", type=float, default=0.6,
                        help="Word ratio threshold for 'word' strategy (default: 0.6)")
    parser.add_argument("--top", type=int, default=5, help="Number of top candidates to show (default: 5)")

    args = parser.parse_args()

    try:
        text = read_input(args.file, args.text)
    except ValueError as e:
        parser.error(str(e))

    # Encrypt
    if args.encrypt:
        if args.key is None:
            parser.error("--key is required for encryption")
        print(encrypt(text, args.key))
        return

    # Decrypt
    if args.decrypt:
        if args.key is None:
            parser.error("--key is required for decryption")
        print(decrypt(text, args.key))
        return

    # Break (brute-force)
    if args.do_break:
        candidates = brute_force(
            text,
            strategy=args.strategy,
            threshold=args.threshold,
            top=args.top,
        )
        if not candidates:
            print("No candidates found. Try lowering --threshold or using --strategy ngram/mixed.")
            return

        print("\nTop Candidates:\n" + "-" * 50)
        for key, pt, score in candidates:
            print(f"Key={key:2d} | Score={score!s:10} | {pt}")


if __name__ == "__main__":
    main()
