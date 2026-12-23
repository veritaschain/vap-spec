"""Optional second cryptographic backend check; no evaluation logic."""
import base64
import json
import pathlib
import subprocess
import tempfile

root = pathlib.Path(__file__).resolve().parent
pack = json.loads((root / "fixtures" / "vectors.json").read_text())
ctx = json.loads((root / "fixtures" / "context.json").read_text())
count = 0
with tempfile.TemporaryDirectory() as tmp:
    d = pathlib.Path(tmp)
    for envelope in pack["records"].values():
        for key, sig in envelope["signatures"]:
            (d / "key.der").write_bytes(base64.b64decode(ctx["keys"][key], validate=True))
            (d / "msg").write_bytes(envelope["signedText"].encode("utf-8"))
            (d / "sig").write_bytes(base64.b64decode(sig, validate=True))
            subprocess.run(["openssl", "pkeyutl", "-verify", "-rawin", "-pubin",
                "-keyform", "DER", "-inkey", str(d / "key.der"), "-in", str(d / "msg"),
                "-sigfile", str(d / "sig")], check=True, capture_output=True)
            count += 1
assert count == 27
print(f"OpenSSL exact-byte signature verification: {count}")
