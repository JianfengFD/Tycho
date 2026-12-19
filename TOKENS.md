# Digital Tycho · Request team tokens

When registration is open, use this helper **once per team**, from the team coordinator's computer. Python 3.9+ and its standard library are sufficient. No email address or GitHub login is needed for open registration.

## First request

Choose how many teammates need access **before** running the command (1, 2 or 3; default 1). From the directory containing `request_tokens.py`:

```sh
python3 request_tokens.py --count 3
```

**Already registered?** If the organizers supplied an original team token or a registration code file, use this command **instead**, including on the first request:

```sh
python3 request_tokens.py --count 3 --credential-file /path/to/original/photography.token
```

An original team token also works directly in the entrant kit. A registration code only authorizes a token request. Do not substitute a token from a self-service batch for the original credential. On Windows replace `python3` with `py -3`; use a private user folder. On macOS/Linux keep the credential file at mode 0600.

By default, the helper creates `.digital-tycho-pool3` in your home folder. The printed directory contains `photography-1.token` through the requested count. Give each teammate one file privately. In the extracted entrant kit, try:

```sh
python3 tycho.py --token-file /path/to/photography-1.token manifest
```

This reads the rules without opening a draw. All tokens have **full access to the same team**, including submitting answers. Coordinate who may submit. Every team has three scored attempts in total; requesting more tokens never creates extra attempts.

## Retries and renewals

- The coordinator should back up `request.key` privately. This file identifies an unregistered team across days and networks. Never publish it, send it to a chatbot or store it inside a repository. Keep all other credentials equally private.
- A team can receive one batch per UTC day. If a response was interrupted, repeat the command with exactly the same count, credential and directory that day. You get the same batch; existing files are never overwritten. Do not delete the directory.
- You **do not need to renew daily**. A later day's successful request replaces the previous self-service batch immediately. Your original organizer-issued token, if any, is unaffected. Keep using the same directory and original credential for renewals. Use `--directory PATH` only to choose a different private location from the start.
- Open registration additionally limits new batches to one per public IPv4 address or IPv6 /64 per UTC day. This is a rate limit, not proof of identity. Shared networks can block other teams, and changing networks can make identification unreliable without your key. If blocked, or if a credential was lost, contact the organizers for verified registration. Do not create another team to bypass the limit. Registered teams are limited by their team ID instead.
- HTTP 429 means wait for the suggested interval or retry today's original request. HTTP 401 means registration is required or your credential was rejected. A 404 can mean issuance is not yet enabled.

## HTTP contract

The helper sends a TLS-verified `POST https://150.109.42.14/tycho3/v1/tokens` with `Content-Type: application/json`, `X-Tycho-Round: digital-tycho-pool3`, and, only for registered teams, `Authorization: Bearer <original credential>`. The JSON object contains exactly `count` (integer 1–3) and `request_id` (a private, stable, randomly generated 32–64 character string from letters, digits, underscore and hyphen; the helper uses 32 random bytes encoded as hex). Never use a team name or a public example as the secret. The successful JSON response contains `round_id`, `day_utc`, `count`, and `tokens`. Do not log the body, response, or credentials.
