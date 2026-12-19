"""Request 1–3 Digital Tycho III team credentials without printing them."""
import argparse
import hashlib
import http.client
import json
import os
from pathlib import Path
import re
import secrets
import ssl
import stat
import sys

ROUND = "digital-tycho-pool3"
HOST = "150.109.42.14"


class Problem(Exception):
    pass


def private(path, directory=False):
    info = path.lstat()
    kind = stat.S_ISDIR if directory else stat.S_ISREG
    if not kind(info.st_mode) or (os.name == "posix" and
            (info.st_uid != os.getuid() or info.st_mode & 0o077)):
        raise Problem("Use a private directory (0700) and private files (0600), without symlinks.")
    if not directory and info.st_size > 512:
        raise Problem("Unexpected credential or state file.")


def mkdir(path):
    path.mkdir(mode=0o700, exist_ok=True)
    private(path, directory=True)


def save(path, data):
    with os.fdopen(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())


def recovery_key(directory, credential):
    # Commit the retry secret before the network call, including on first use.
    path = directory / "request.key"
    identity = hashlib.sha256(credential.encode()).hexdigest() if credential else "public"
    if not path.exists():
        save(path, (identity + "\n" + secrets.token_hex(32) + "\n").encode())
    private(path)
    lines = path.read_text(encoding="ascii").splitlines()
    if len(lines) != 2 or lines[0] != identity or not re.fullmatch("[a-f0-9]{64}", lines[1]):
        raise Problem("Use the original directory and credential. Do not replace request.key.")
    return lines[1]


def claim(count, request_id, credential):
    headers = {"Content-Type": "application/json", "X-Tycho-Round": ROUND}
    if credential:
        headers["Authorization"] = "Bearer " + credential
    conn = http.client.HTTPSConnection(HOST, timeout=30, context=ssl.create_default_context())
    try:
        conn.request("POST", "/tycho3/v1/tokens",
                     body=json.dumps(dict(count=count, request_id=request_id)).encode(), headers=headers)
        response = conn.getresponse()
        if response.status != 200:
            notes = {401: "Check whether your team needs a valid registration credential.",
                     404: "Token requests may not be enabled yet.",
                     429: "Rate limit. For today's batch retry with the original directory, credential and count."}
            hint = notes.get(response.status, "Retry later with the same options.")
            wait = response.getheader("Retry-After", "")
            if re.fullmatch("[0-9]{1,5}", wait):
                hint += f" Retry after {wait} seconds for a new request."
            raise Problem(f"HTTP {response.status}. {hint}")
        raw = response.read(4097)
        if len(raw) > 4096 or response.getheader("Content-Type", "").split(";")[0] != "application/json":
            raise Problem("Unexpected response. No credentials saved.")
        result = json.loads(raw)
    finally:
        conn.close()
    tokens, day = result["tokens"], result["day_utc"]
    if (result["round_id"] != ROUND or result["count"] != count or
            not re.fullmatch("[0-9]{4}-[0-9]{2}-[0-9]{2}", day) or
            not isinstance(tokens, list) or len(tokens) != count or len(set(tokens)) != count or
            any(not re.fullmatch("[A-Za-z0-9_-]{32,128}", t) for t in tokens)):
        raise Problem("Unexpected response. No credentials saved.")
    return day, tokens


def main(args=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--count", choices=(1, 2, 3), type=int, default=1)
    p.add_argument("--directory", type=Path, default=Path.home() / ".digital-tycho-pool3")
    p.add_argument("--credential-file", type=Path, help="Original team token or registration code file")
    a = p.parse_args(args)
    try:
        credential = None
        if a.credential_file:
            private(a.credential_file)
            credential = a.credential_file.read_text(encoding="ascii").rstrip("\r\n")
            if not re.fullmatch("[A-Za-z0-9_-]{32,128}", credential):
                raise Problem("Invalid credential file.")
        mkdir(a.directory)
        key = recovery_key(a.directory, credential)
        day, tokens = claim(a.count, key, credential)
        output = a.directory / day
        mkdir(output)
        for i, token in enumerate(tokens, 1):
            path = output / f"photography-{i}.token"
            data = (token + "\n").encode()
            if path.exists():
                private(path)
                if path.read_bytes() != data:
                    raise Problem("Existing file differs; no file was overwritten. Keep request.key.")
            else:
                save(path, data)
        print(f"Ready: {len(tokens)} team token(s) in {output}. Keep request.key private.")
        return 0
    except Problem as error:
        print(error, file=sys.stderr)
    except (OSError, http.client.HTTPException, ValueError, TypeError, KeyError, RecursionError):
        print("Check files and connectivity. Keep request.key; retry with identical options.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
