from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field, HttpUrl
from typing import List, Optional
from enum import Enum
import re

app = FastAPI(title="Book Collection API - Semana 2")

# ----- ENUMS -----
class BookStatus(str, Enum):
    pendiente = "pendiente"
    leyendo = "leyendo"
    terminado = "terminado"

class Genre(str, Enum):
    fantasia = "fantasía"
    ciencia_ficcion = "ciencia ficción"
    misterio = "misterio"
    romance = "romance"
    historia = "historia"

# ----- MODELO -----
class Book(BaseModel):
    id: int
    title: str = Field(..., min_length=1, max_length=100)
    author: str = Field(..., min_length=1, max_length=50)
    genre: Genre
    pages: int = Field(..., gt=1)
    rating: Optional[int] = Field(None, ge=1, le=5)
    status: BookStatus = BookStatus.pendiente
    url: Optional[HttpUrl] = None

# ----- BASE DE DATOS EN MEMORIA -----
books_db: List[Book] = [
    Book(id=1, title="Cien años de soledad", author="Gabriel García Márquez", genre=Genre.historia, pages=417, rating=5, status=BookStatus.terminado),
    Book(id=2, title="El Hobbit", author="J.R.R. Tolkien", genre=Genre.fantasia, pages=310, rating=4, status=BookStatus.leyendo),
    Book(id=3, title="Dune", author="Frank Herbert", genre=Genre.ciencia_ficcion, pages=604, rating=5, status=BookStatus.pendiente),
]

# ----- ENDPOINTS -----

@app.get("/books", response_model=List[Book])
def get_books():
    return books_db

@app.get("/books/{book_id}", response_model=Book)
def get_book(book_id: int):
    book = next((b for b in books_db if b.id == book_id), None)
    if not book:
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    return book

@app.post("/books", response_model=Book)
async def add_book(book: Book):
    # Validación ISBN ficticia en el título
    if not re.match(r"^[A-Za-z0-9\s]+$", book.title):
        raise HTTPException(status_code=400, detail="Título inválido, solo letras y números")
    books_db.append(book)
    return book

@app.put("/books/{book_id}", response_model=Book)
def update_book(book_id: int, updated_book: Book):
    for i, b in enumerate(books_db):
        if b.id == book_id:
            books_db[i] = updated_book
            return updated_book
    raise HTTPException(status_code=404, detail="Libro no encontrado")

@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    for i, b in enumerate(books_db):
        if b.id == book_id:
            books_db.pop(i)
            return {"msg": "Libro eliminado"}
    raise HTTPException(status_code=404, detail="Libro no encontrado")

# ----- BÚSQUEDAS Y FILTROS -----
@app.get("/books/search/", response_model=List[Book])
def search_books(title: Optional[str] = None, author: Optional[str] = None):
    results = books_db
    if title:
        results = [b for b in results if title.lower() in b.title.lower()]
    if author:
        results = [b for b in results if author.lower() in b.author.lower()]
    return results

@app.get("/books/filter/", response_model=List[Book])
def filter_books(genre: Optional[Genre] = None, status: Optional[BookStatus] = None):
    results = books_db
    if genre:
        results = [b for b in results if b.genre == genre]
    if status:
        results = [b for b in results if b.status == status]
    return results

# ----- ASYNC EXTRA -----
@app.get("/books/{book_id}/metadata")
async def get_book_metadata(book_id: int):
    book = next((b for b in books_db if b.id == book_id), None)
    if not book:
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    return {"id": book.id, "title": book.title, "author": book.author, "length": f"{book.pages} páginas"}
