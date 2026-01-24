FROM golang:1.25 AS build-env
WORKDIR /usr/src/app
COPY main.go .
RUN go build -v -o /usr/local/bin/app main.go

CMD ["app"]