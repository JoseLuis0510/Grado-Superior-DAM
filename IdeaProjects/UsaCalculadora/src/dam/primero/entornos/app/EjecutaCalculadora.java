package dam.primero.entornos.app;

// Importamos la clase Calculadora que está en la librería (el .jar)
import dam.primero.entornos.Calculadora;

/**
 * Programa principal que usa la librería Calculadora.
 */
public class EjecutaCalculadora {

    public static void main(String[] args) {
        // 1. Creamos un objeto de tipo Calculadora
        Calculadora calc = new Calculadora();

        // 2. Definimos dos números de prueba
        int x = 10;
        int y = 4;

        // 3. Llamamos a los métodos de la librería y mostramos los resultados
        System.out.println("Suma: " + calc.sumar(x, y));
        System.out.println("Resta: " + calc.restar(x, y));
        System.out.println("Multiplicación: " + calc.multiplicar(x, y));
        System.out.println("División: " + calc.dividir(x, y));

        // 4. Probamos el caso de error (dividir entre 0)
        try {
            System.out.println("División entre 0: " + calc.dividir(x, 0));
        } catch (ArithmeticException e) {
            System.out.println("Error controlado: " + e.getMessage());
        }
    }
}
