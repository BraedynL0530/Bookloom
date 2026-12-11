package internal

import (
	"crypto/rand"
	"database/sql"
	"encoding/json"
	"net"
	"net/http"
	"sync"

	"github.com/skip2/go-qrcode"
)

type Server struct {
	wg  *sync.WaitGroup
	db  *sql.DB
	Mux *http.ServeMux
	id  string
}

type QrResponse struct {
	Qr []byte `json:"qr"`
}

func NewServer(db *sql.DB, wg *sync.WaitGroup) *Server {
	mux := http.NewServeMux()
	return &Server{
		id:  rand.Text()[:6], //may make ts public but may not needed to
		db:  db,
		wg:  wg, // currently unused(intended use is sessions)
		Mux: mux,
	}
}

func getIp() (net.IP, error) { // wrote my self ai assited for the how to.
	conn, err := net.Dial("udp", "8.8.8.8:80")

	if err != nil {
		return nil, err
	}

	defer conn.Close()

	localAdrr := conn.LocalAddr().(*net.UDPAddr)
	return localAdrr.IP, nil
}

func (s *Server) SetupRoute() { // tells it to make the endpoint
	s.Mux.HandleFunc("POST /api/set-route", func(w http.ResponseWriter, r *http.Request) {

		//needs to serve api
		ip, err := getIp()
		if err != nil {
			http.Error(w, "could not get ip", 500)
		}

		link := "http://" + ip.String() + "/session/" + s.id

		png, err := qrcode.Encode(link, qrcode.Medium, 256) // stupid docs fulled me []png is not needed
		if err != nil {
			http.Error(w, "could not generate qr", 500)
		}

		resp := QrResponse{ // display in pyqt app!
			Qr: png,
		}

		w.Header().Set("Content-Type", "application/json")
		w.WriteHeader(http.StatusOK)
		json.NewEncoder(w).Encode(resp)

		//dunno what status? its not creating a record so id assume status OK?
		//then we to  return the books in json form?

	})
}

func (s *Server) servePage() {
	s.Mux.HandleFunc("GET /session/"+s.id, func(w http.ResponseWriter, r *http.Request) {
		http.ServeFile(w, r, "../web/index.html")
	})
}

func (s *Server) getBooks() {
	s.Mux.HandleFunc("Get /api/books/"+s.id, func(w http.ResponseWriter, r *http.Request) { //setup sql querying
		w.Header().Set("Content-Type", "application/json")
		w.WriteHeader(http.StatusCreated) // place at end or near end NOT top
	})
}

func FindSessions() []*Server { // i wanna use conn or similar to scan network 4 endpoints!
	return nil
}
