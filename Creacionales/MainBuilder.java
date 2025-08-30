class Book {
    private String title;
    private String author;
    private String genre;
    private int year; 
    private boolean available;

   
    public void setTitle(String title) { this.title = title; }
    public void setAuthor(String author) { this.author = author; }
    public void setGenre(String genre) { this.genre = genre; }
    public void setYear(int year) { this.year = year; }
    public void setAvailable(boolean available) { this.available = available; }

    @Override
    public String toString() {
        return "Libro [Título=" + title + ", Autor=" + author + ", Género=" + genre +
               ", Año=" + year + ", Disponible=" + available + "]";
    }
}


class BookBuilder {
    private Book book;

    public BookBuilder() {
        book = new Book();
    }

    public BookBuilder setTitle(String title) { book.setTitle(title); return this; }
    public BookBuilder setAuthor(String author) { book.setAuthor(author); return this; }
    public BookBuilder setGenre(String genre) { book.setGenre(genre); return this; }
    public BookBuilder setYear(int year) { book.setYear(year); return this; }
    public BookBuilder setAvailable(boolean available) { book.setAvailable(available); return this; }

    public Book build() { return book; }
}


public class MainBuilder {
    public static void main(String[] args) {
      
        Book book1 = new BookBuilder()
                        .setTitle("Cien años de soledad")
                        .setAuthor("Gabriel García Márquez")
                        .setGenre("Novela")
                        .setYear(1967)
                        .setAvailable(true)
                        .build();

        Book book2 = new BookBuilder()
                        .setTitle("El Principito")
                        .setAuthor("Antoine de Saint-Exupéry")
                        .setGenre("Infantil")
                        .setYear(1943)
                        .setAvailable(false)
                        .build();

        System.out.println(book1);
        System.out.println(book2);
    }
}
