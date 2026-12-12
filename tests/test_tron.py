import sys
sys.path.insert(0, "src")
from tron_toolkit.cli import tron_address, validate


def test_tron():
    address = tron_address(1)
    assert address.startswith("T") and len(address) == 34
    assert validate(address)
    assert not validate(address[:-1] + "1")


if __name__ == "__main__":
    import traceback
    failed = 0
    for _name, _fn in sorted(globals().items()):
        if _name.startswith("test_") and callable(_fn):
            try:
                _fn()
                print(f"PASS {_name}")
            except Exception:
                failed += 1
                traceback.print_exc()
    raise SystemExit(1 if failed else 0)
