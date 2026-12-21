package Pruebas;

public class Calculadora {

    public static void main(String[] args) {
        Calculadora miCalculadora = new Calculadora();
        int resultado1 = miCalculadora.sumar(2, 3);
        System.out.println(resultado1);
        int resultado2 = miCalculadora.restar(2, 3);
        System.out.println(resultado2);
    }

    public int sumar(int numero1, int numero2) {
        int suma = numero1 + numero2;
        return suma;
    }

    public int restar(int numero1, int numero2) {
        int resta = numero1 + numero2;
        return resta;
    }

}
