package BoletínFuncionesVarias;

import java.util.Scanner;

public class Tarea3BoletínFuncionesVarias {
    public static void main(String[] args) {
        Tarea3BoletínFuncionesVarias miConversor = new Tarea3BoletínFuncionesVarias();
        int opcion = 9;
        Scanner sc = new Scanner(System.in);

        do {
            System.out.println("Menu elige la opción");
            System.out.println("1. Decimal a binario");
            System.out.println("2. Binario a decimal");
            System.out.println("Salir");

            opcion = sc.nextInt();
            switch (opcion) {
                case 1: {
                    System.out.println("Pasando a binario");
                    String resultadoBinario = miConversor.decimalABinario(28);
                    System.out.println(resultadoBinario);
                }
                case 2: {
                    System.out.println("Pasando a decimal");
                    String resultadoDecimal = miConversor.binarioADecimal(11100);
                }
            }

        } while (opcion != 0);

    }

    public String decimalABinario(int numero) {
        int decimal = numero;
        String binario = "";
        while (decimal != 0) {
            int modulo = decimal % 2;
            decimal = decimal / 2;
            binario = modulo + binario;
        }
        return binario;
    }

    public String binarioADecimal(int numero) {
        String decimal ="";
        return decimal;
    }
}
