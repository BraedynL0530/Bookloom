package main

import (
	"log"
	"net/http"
	"network/internal" // im unsure as to why it wont import my own pkg
)

func main() {
	// need to have python call this or something? because if i just make a server it makes find sessions useless! can also communicate via stdin i think thats the play
	srv := internal.NewServer()
	log.Fatal(http.ListenAndServe("", srv.Mux))
}
