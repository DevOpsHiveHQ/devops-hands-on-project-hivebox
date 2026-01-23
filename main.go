package main

import "fmt"

func version() string {
	return "v0.0.1"
}

func main() {
	ver := version()
	fmt.Println(ver)
}
