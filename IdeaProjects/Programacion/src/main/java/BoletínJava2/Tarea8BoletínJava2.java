package BoletínJava2;

import java.util.Scanner;
import java.util.TreeMap;

public class Tarea8BoletínJava2 {
    static void main() {
        Scanner escaner = new Scanner(System.in);
        boolean sigue = true;
        while (sigue) {
            System.out.println("Dime la edad:");
            int edad = escaner.nextInt();
            float descuento;
            descuento = 0.1F;

            if (edad < 0) {
                sigue = false;
            }

            else {
                if (edad > 60) {
                    descuento = 0.3F;
                }

                System.out.println("Introduce el precio del producto:");
                float precio = escaner.nextFloat();
                float importeDescuento = precio * descuento;
                float precioFinal = precio - importeDescuento;
                System.out.println("Precio sin descuento:" + precio);
                System.out.println("Descuento aplicado:" + descuento);
                System.out.println("Precio final:" + precioFinal);
            }
        }
    }
}
