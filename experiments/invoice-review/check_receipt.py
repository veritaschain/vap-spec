"""Recompute the single published receipt example using Python 3 and OpenSSL 3+."""

import base64
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
PIN = "ff16ef2570b31950cadad8c4db2d592570a01c578175a85d2bf0560078390709"


def digest(data):
    return hashlib.sha256(data).digest()


def verify(directory, key, record):
    message = record["text"].encode("utf-8")
    signature = base64.b64decode(record["signature"], validate=True)
    (directory / "key.pem").write_text(key, encoding="ascii")
    (directory / "message").write_bytes(message)
    (directory / "sig").write_bytes(signature)
    subprocess.run(
        ["openssl", "pkeyutl", "-verify", "-rawin", "-pubin", "-inkey", "key.pem",
         "-in", "message", "-sigfile", "sig"],
        cwd=directory, check=True, stdout=subprocess.DEVNULL,
    )
    return digest(message + signature)


def parent(left, right):
    return digest(b"\x01" + left + right)


def main():
    raw = (HERE / "receipt-example.json").read_bytes()
    if digest(raw).hex() != PIN:
        raise ValueError("Unexpected example file")
    example = json.loads(raw)
    keys, receipt = example["keys"], example["proof"]
    with tempfile.TemporaryDirectory() as scratch:
        directory = Path(scratch)
        statement = verify(directory, keys["matcher"], example["statement"])
        for record in (receipt["checkpoint"], example["earlier"], example["alternate"]):
            verify(directory, keys["log"], record)

    # Build the entire four-entry tree from the labels and signed statement.
    a, b, c = [digest(b"\x00" + digest(label)) for label in (b"entry A", b"entry B", b"entry C")]
    ab = parent(a, b)
    cd = parent(c, digest(b"\x00" + statement))
    root = parent(ab, cd).hex()
    if json.loads(receipt["checkpoint"]["text"]) != {"log": "demo-4", "size": 4, "root": root}:
        raise ValueError("Checkpoint differs from reconstructed tree")
    if receipt["inclusion"] != {"digest": statement.hex(), "ab": ab.hex(), "c": c.hex()}:
        raise ValueError("Unexpected inclusion path")
    paths = [{"size": n, "a": a.hex(), "b": b.hex(), "cd": cd.hex()} for n in (1, 2)]
    if receipt["consistency"] != paths:
        raise ValueError("Unexpected prefix paths")
    for field, agrees in (("earlier", True), ("alternate", False)):
        prior = json.loads(example[field]["text"])
        if prior["log"] != "demo-4" or prior["size"] != 2 or (prior["root"] == ab.hex()) != agrees:
            raise ValueError(f"Unexpected comparator {field}")
    print("4 Ed25519 signatures verified. Both prefix paths and the inclusion path agree.")
    print(f"Signed statement SHA-256 = {statement.hex()}")
    print(f"Two-entry root = {ab.hex()} (earlier matches, alternate differs)")
    print(f"Four-entry root = {root}")


if __name__ == "__main__":
    main()
