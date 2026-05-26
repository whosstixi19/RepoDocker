package main

import (
	"fmt"
	"log"
	"net/http"
)

func main() {
	http.HandleFunc("/", func(w http.ResponseWriter, r *http.Request) {
		fmt.Fprintf(w, `{"mensaje": "Practica 4: Multi-stage Build en Go", "status": "ok"}`)
	})

	http.HandleFunc("/health", func(w http.ResponseWriter, r *http.Request) {
		fmt.Fprintf(w, `{"status": "healthy"}`)
	})

	port := ":8080"
	log.Printf("Servidor Go corriendo en puerto %s", port)
	log.Fatal(http.ListenAndServe(port, nil))
}
