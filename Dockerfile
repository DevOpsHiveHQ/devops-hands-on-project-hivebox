FROM python:3.14-alpine

WORKDIR /usr/src/app

COPY app.py ./

CMD [ "python", "./app.py" ]