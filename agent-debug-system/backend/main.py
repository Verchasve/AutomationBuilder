import uvicorn

try:
    from .app import app
except ImportError:
    from app import app


def run() -> None:
    uvicorn.run(app, host='0.0.0.0', port=7000, reload=True)

if __name__ == '__main__':
    run()