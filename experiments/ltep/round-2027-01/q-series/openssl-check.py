"""Author-side independent crypto backend, not an independent semantic implementation."""
import base64
import json
import pathlib
import subprocess
import tempfile

root = pathlib.Path(__file__).resolve().parent
context = json.loads((root / "fixtures/context.json").read_text())
vectors = json.loads((root / "fixtures/vectors.json").read_text())
envelopes = [context["history"]]
for v in vectors:
    envelopes.extend([v["firstProof"], v["renewal"], *v["originals"]])
    for e in v["originals"]:
        inner = json.loads(e["signedText"])
        if "certificate" in inner:
            envelopes.append(inner["certificate"])
seen = set()
with tempfile.TemporaryDirectory() as td:
    path = pathlib.Path(td)
    for e in envelopes:
        ident = (e["keyId"], e["signedText"], e["signature"])
        if ident in seen:
            continue
        (path / "key.der").write_bytes(bytes.fromhex(context["keys"][e["keyId"]]["spki"]))
        (path / "message").write_bytes(e["signedText"].encode("utf-8"))
        sig = base64.b64decode(e["signature"], validate=True)
        if len(sig) != 64 or base64.b64encode(sig).decode() != e["signature"]:
            raise ValueError("noncanonical Ed25519 signature")
        (path / "signature").write_bytes(sig)
        subprocess.run(["openssl", "pkeyutl", "-verify", "-pubin", "-keyform", "DER",
                        "-inkey", str(path / "key.der"), "-rawin", "-in", str(path / "message"),
                        "-sigfile", str(path / "signature")], check=True, capture_output=True)
        seen.add(ident)
print(f"{len(seen)}/{len(seen)} distinct envelope signatures verified (OpenSSL)")
