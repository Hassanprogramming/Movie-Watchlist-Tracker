import sys
import os

# ADD src to python path
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))


from src.configs.dispatcher import create_app

app = create_app()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.configs.dispatcher:app", host="0.0.0.0", port=8000, reload=True)