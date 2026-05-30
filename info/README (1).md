# XpyQ Linear Algebra SDK

This version moves the deployment URL into an internal config file so normal users only work with an API key.

## Files

- `config.py` — internal deployment config
- `la_client.py` — Python SDK
- `test_app.py` — example test script
- `requirements.txt` — dependencies

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Test

1. Edit `test_app.py` and replace `PUT_REAL_API_KEY_HERE` with a valid API key.
2. Run:

```bash
python test_app.py
```

## Normal usage

```python
from la_client import LinearAlgebraClient

client = LinearAlgebraClient(api_key="YOUR_API_KEY")
print(client.health())
print(client.matmul([[1, 2], [3, 4]], [[5, 6], [7, 8]]))
```

## Advanced override

Override the hidden base URL if needed:

```bash
export XPYQ_LA_BASE_URL="https://other-endpoint.example.com"
```

or

```python
client = LinearAlgebraClient.from_base_url(
    base_url="https://other-endpoint.example.com",
    api_key="YOUR_API_KEY",
)
```
