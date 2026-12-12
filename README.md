# Tron Toolkit

Derive a Tron address from a secret key (Keccak-256 account hash, 0x41 prefix, base58check) and validate address checksums.

Standard library only. Offline. No dependencies.

## Install

```bash
pip install git+https://github.com/deyman12/tron-toolkit.git
```

## Usage

```bash
tron-toolkit address
tron-toolkit validate T...
```

## Notes

- Tron accounts are Ethereum-style keys in Bitcoin-style encoding; the same secret controls both.

## License

MIT
