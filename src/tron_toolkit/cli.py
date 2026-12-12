"""Tron Toolkit CLI."""
import argparse
import getpass
import hashlib
import sys

from tron_toolkit._keccak import keccak256
from tron_toolkit._secp import b58check, point_mul

B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZ" \
      "abcdefghijkmnopqrstuvwxyz"


def tron_address(secret: int) -> str:
    x, y = point_mul(secret)
    pub = x.to_bytes(32, "big") + y.to_bytes(32, "big")
    account = keccak256(pub)[-20:]
    return b58check(b"\x41" + account)


def validate(address: str) -> bool:
    value = 0
    for char in address:
        if char not in B58:
            return False
        value = value * 58 + B58.index(char)
    raw = value.to_bytes(25, "big")
    payload, checksum = raw[:-4], raw[-4:]
    expect = hashlib.sha256(hashlib.sha256(
        payload).digest()).digest()[:4]
    return payload[0] == 0x41 and checksum == expect

def read_secret():
    return int(getpass.getpass(
        "Secret key (hex, hidden): "), 16)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="tron-toolkit")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("address")
    v = sub.add_parser("validate")
    v.add_argument("address")
    args = parser.parse_args(argv)
    if args.cmd == "address":
        print(tron_address(read_secret()))
        return 0
    ok = validate(args.address)
    print("valid" if ok else "INVALID")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
