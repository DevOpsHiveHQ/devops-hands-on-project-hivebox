FROM python:3-alpine

COPY . /hivebox

CMD ["python", "/hivebox/app.py"]