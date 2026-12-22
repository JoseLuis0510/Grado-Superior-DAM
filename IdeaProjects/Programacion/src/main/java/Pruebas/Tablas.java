package Pruebas;

public class Tablas {
    public static void main(String[] args) {
        int [] notas = new int [10];
        notas[0] = 5;
        notas[1] = 7;
        System.out.println(notas.length);

        int nuevasNotas [] = {1, 2, 3, 4};

        for (int elemento : nuevasNotas) {
            System.out.println(elemento);
        }

        System.out.println("============");

        for (int i = 0; i < nuevasNotas.length; i++) {
            System.out.println(nuevasNotas[i]);
        }
    }
}
