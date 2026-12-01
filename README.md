
<img width="1875" height="220" alt="image" src="https://github.com/user-attachments/assets/057ff883-86b5-4683-8d82-2f8a631a4404" />

# Tiny Local HTTP Service

A small Python HTTP service packaged for a laptop. It uses only the Python standard library and Docker Compose; there is no cloud account or payment setup.

## Run it

With Docker and the Compose plugin installed, start it with one command:

```sh
docker compose up --build -d
```

The service listens on `http://localhost:8000` and is published only to the local machine.

## Check it

```sh
curl -fsS http://localhost:8000/healthz
```

In Windows PowerShell, use `curl.exe` in place of `curl`.

Expected response: `{"status": "ok"}`. `docker compose ps` also shows the container health as `healthy` after its first successful check.

Try the other endpoint:

```sh
curl -fsS 'http://localhost:8000/api/hello?name=Ada'
```

Expected response: `{"message": "Hello, Ada!"}`. The name is optional and defaults to `World`.

## Recovery and logs

Compose restarts the container after a process crash (`unless-stopped`). The health check reports whether `/healthz` responds; Docker Compose does not restart a process solely because it is unhealthy. Inspect recent logs with `docker compose logs --tail=50 service`, then stop the service with `docker compose down`.

One useful alert for a larger setup is “container health has been unhealthy for one minute”: it signals that the service is not answering its health endpoint, and the first check is the container log.

## Tests

Python 3.10 or newer is enough to run the tests locally:

```sh
python -m unittest discover -s tests -v
```

## What I would change next

If this grew beyond one laptop, I would add request metrics and a deployment strategy that can replace an instance without interrupting requests. This single-container Compose setup makes no zero-downtime update promise.
