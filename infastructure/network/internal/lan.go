package internal

import (
	"crypto/rand"
	"database/sql"
	"net/http"
	"sync"
)

type Server struct {
	wg  *sync.WaitGroup
	db  *sql.DB
	mux *http.ServeMux
	id  string
}

func NewServer(db *sql.DB, wg *sync.WaitGroup) *Server {
	mux := http.NewServeMux()
	return &Server{
		id:  rand.Text()[:6], // lol im stupid
		db:  db,
		wg:  wg,
		mux: mux,
	}
}

func (s *Server) ServePage() {} // i lowkey dont care anymore

func (s *Server) getBooks() {
	s.mux.HandleFunc("Get /api/books/"+s.id, func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		//dunno what status? its not creating a record so id assume status OK?
		//then we to  return the books in json form?
	})
}

func FindSessions() []*Server {

}
