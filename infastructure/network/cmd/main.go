package main

import (
	"log"
	"net/http"
	"network/internal" // im unsure as to why it wont import my own pkg
)

func main() { // basic functionality but i think this will be a V2 feature, for now ill focus on getting stuff to actually work
	srv := internal.NewServer()
	log.Fatal(http.ListenAndServe("", srv.Mux))
}
