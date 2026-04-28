const API = "http://127.0.0.1:8000/api/books/";

async function loadBooks() {
    const res = await fetch(API);
    const data = await res.json();

    let output = "";
    data.forEach(book => {
        output += `<li>${book.title} (${book.quantity})</li>`;
    });

    document.getElementById("books").innerHTML = output;
}