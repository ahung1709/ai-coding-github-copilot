package main

import (
    "fmt"
    "log"
    "net/http"
)

func main() {
    http.HandleFunc("/", handler)
    log.Fatal(http.ListenAndServe(":8080", nil))
}

func handler(w http.ResponseWriter, r *http.Request) {
    fmt.Fprintf(w, "Hello, World!")
}

// package main

// import (
//     "log"
//     "net/http"

//     "github.com/gorilla/mux"
//     "go-microservice-boilerplate/internal/handler"
// )

// func main() {
//     r := mux.NewRouter()
//     r.HandleFunc("/health", handler.HealthCheck).Methods("GET")
//     r.HandleFunc("/api/v1/resource", handler.GetResource).Methods("GET")

//     log.Println("Starting server on :8080")
//     if err := http.ListenAndServe(":8080", r); err != nil {
//         log.Fatalf("could not start server: %v\n", err)
//     }
// }