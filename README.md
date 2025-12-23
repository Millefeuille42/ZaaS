# Zass (Zoo as a Service)

A lightweight FastAPI service that translates human text into animal noises. It supports pagination, rate limiting, and flexible configuration via Environment variables, TOML, or YAML.

---

## Setup
The package management is done using UV.

### Install dependencies
```bash
uv venv
uv sync
source .venv/bin/activate  # Optional
```

### Configuration

Zass prioritizes configuration in this order:
1.  **Environment Variables** (Prefix `ZASS__`)
2.  **TOML File** (`config.toml`)
3.  **YAML File** (`config.yaml`)
4.  **Defaults**

### Configuration Options
| Key | Type | Default                 | Description |
| :--- | :--- |:------------------------| :--- |
| `bind` | `str` | `127.0.0.1`             | Host to bind the server to. |
| `port` | `int` | `8080`                  | Port to listen on. |
| `access_url` | `str` | `http://127.0.0.1:8080` | Public URL for the service. |
| `allowed_origins` | `str` | `*`                     | Comma-separated CORS origins. |

### Example `config.toml`
```toml
bind = "0.0.0.0"
port = 9000
allowed_origins = "*"
```

### Example Environment Variable
```dotenv
export ZASS__PORT=3000
export ZASS__BIND=0.0.0.0
```

---

## Running
### Development Mode (Hot Reload)
```bash
uv run fastapi dev zass
# OR directly via uvicorn if installed
uvicorn zass:app --reload
```

### Production
```bash
gunicorn zass:app -w 4 -k uvicorn.workers.UvicornWorker
```

Once running, Swagger documentation is available at http://localhost:8080/docs

## Usage
### List Animals
```HTTP
GET /animal/?offset=0&limit=10
```
Response: `["cat", "dog", "giraffe"]`

### Translate Text
Send raw text (Content-Type: text/plain) to an animal endpoint.

```bash
curl -X POST "http://localhost:8080/animal/cat" \
     -H "Content-Type: text/plain" \
     --data "Hello world I am hungry"
```
Response: `meow rouaw maou purr meow`

## Contributing
We welcome new animals! To add a new animal to the zoo:

Create the Module: Create a new file: `zass/services/animals/<animal_name>.py`.

Define the Logic: Write a function that accepts a str and returns a str. 
Name the function after the animal's primary noise (or action).

```python
# zass/services/animals/cow.py
def moo(data: str) -> str:
    return "moo " * len(data.split())
```
Register the Animal: Import your module in `zass/services/animal.py` and add it to the `ANIMALS` dictionary.

```python
# zass/services/animal.py
from zass.services.animals import cat, dog, cow  # <--- Import here

ANIMALS = {
    "cat": cat.meow,
    "dog": dog.bark,
    "cow": cow.moo,  # <--- Register here
}
```
Test: Run the app and verify POST `/animal/cow` works.

## License
MIT License. See [LICENSE](LICENSE) for details.