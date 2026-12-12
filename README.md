# fastapi_example

A tiny [FastAPI](https://fastapi.tiangolo.com/) service that draws Lotto 6/45 numbers, packaged with Docker.
It is meant as a minimal, copy-friendly template for shipping a Python API in a container.

> 한국어 요약: 로또 번호(1~45 중 6개)를 뽑아 주는 FastAPI 예제입니다. Docker 한 줄로 띄울 수 있어서 FastAPI 배포 템플릿으로 쓰기 좋습니다.

## Quick start

### Docker (recommended)

```bash
docker compose up --build
# or, without compose:
docker build -t lotto-api . && docker run --rm -p 8660:8660 lotto-api
```

### Local Python

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:application --reload --port 8660
```

Then open <http://localhost:8660/docs> for the interactive Swagger UI.

## API

| Method | Path       | Description                                   |
| ------ | ---------- | --------------------------------------------- |
| GET    | `/`        | One sorted set of 6 unique numbers            |
| GET    | `/{count}` | `count` sets (1 to 100), keyed `"1"`…`"count"` |

```bash
$ curl localhost:8660/
"[ 3 11 19 27 33 42]"

$ curl localhost:8660/3
{"1":"[ 2  8 14 21 35 40]","2":"[ 5  9 17 23 31 44]","3":"[ 1  6 12 28 37 45]"}
```

A `count` outside 1 to 100 returns `422 Unprocessable Entity`.

## Project layout

```
.
├── main.py              # FastAPI app (entry point: main:application)
├── tests/test_main.py   # API tests
├── requirements.txt     # runtime dependencies
├── requirements-dev.txt # + pytest, httpx
├── Dockerfile           # python:3.12-slim image, serves on port 8660
└── docker-compose.yml
```

## Tests

```bash
pip install -r requirements-dev.txt
pytest
```

## Requirements

Python 3.9 or newer, or Docker.
