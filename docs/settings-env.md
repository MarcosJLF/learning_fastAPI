```bash
mkdir ml-api && cd ml-api
python -m venv .venv

# activate (Linux/Mac)
source .venv/bin/activate

# activate (Windows)
.venv\Scripts\activate

pip install fastapi uvicorn

pip freeze > requirements.txt
```


#### Run 

```bash
uvicorn main:app --reload

```