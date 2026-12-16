package dam.primero.entornos;

/**
 * Clase Calculadora.
 * Librería sencilla con las cuatro operaciones aritméticas básicas.
 * Autor/a: (escribe aquí tu nombre)
 */
public class Calculadora {

    // Suma dos números enteros y devuelve el resultado
    public int sumar(int a, int b) {
        return a + b;
    }

    // Resta el segundo número al primero
    public int restar(int a, int b) {
        return a - b;
    }

    // Multiplica dos números enteros
    public int multiplicar(int a, int b) {
        return a * b;
    }

    // Divide a entre b y devuelve un double (con decimales)
    // Si b vale 0 lanzamos una excepción, porque no se puede dividir entre 0
    public double dividir(int a, int b) {
        if (b == 0) {
            throw new ArithmeticException("No se puede dividir entre 0");
        }
        return (double) a / b; // convertimos a double para no perder decimales
    }
}