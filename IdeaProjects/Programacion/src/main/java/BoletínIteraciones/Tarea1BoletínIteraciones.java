package BoletínIteraciones;

import java.util.Scanner;

public class Tarea1BoletínIteraciones {
    static void main() {

        System.out.println("Dime el grupo:");
        Scanner escaner = new Scanner(System.in);
        String grupo = escaner.nextLine();

        float notaMediaFinal = 0;
        String nombreAlumnoFinal = "";

        if (grupo.equals("A")) {
            for (int i = 0; i < 5; i++) {
                System.out.println("Dime el nombre del alumno:");
                String nombreAlumno = escaner.nextLine();


                System.out.println("Dime la nota del 1er trimestre:");
                float nota1 = escaner.nextFloat();
                escaner.nextLine();
                System.out.println("Dime la nota del 2o trimestre:");
                float nota2 = escaner.nextFloat();
                escaner.nextLine();
                System.out.println("Dime la nota del 3er trimestre:");
                float nota3 = escaner.nextFloat();
                escaner.nextLine();

                float notaMedia = (nota1 + nota2 + nota3) / 3;

                if (notaMediaFinal <= notaMedia) {
                    notaMediaFinal = notaMedia;
                    nombreAlumnoFinal = nombreAlumno;
                }
            }
        }
        if (grupo.equals("B")) {
            for (int i = 0; i < 8; i++) {
                System.out.println("Dime el nombre del alumno:");
                String nombreAlumno = escaner.nextLine();


                System.out.println("Dime la nota del 1er trimestre:");
                float nota1 = escaner.nextFloat();
                escaner.nextLine();
                System.out.println("Dime la nota del 2o trimestre:");
                float nota2 = escaner.nextFloat();
                escaner.nextLine();
                System.out.println("Dime la nota del 3er trimestre:");
                float nota3 = escaner.nextFloat();
                escaner.nextLine();

                float notaMedia = (nota1 + nota2 + nota3) / 3;

                if (notaMediaFinal <= notaMedia) {
                    notaMediaFinal = notaMedia;
                    nombreAlumnoFinal = nombreAlumno;
                }
            }
        }
        if (grupo.equals("C")) {
            for (int i = 0; i < 1; i++) {
                System.out.println("Dime el nombre del alumno:");
                String nombreAlumno = escaner.nextLine();


                System.out.println("Dime la nota del 1er trimestre:");
                float nota1 = escaner.nextFloat();
                escaner.nextLine();
                System.out.println("Dime la nota del 2o trimestre:");
                float nota2 = escaner.nextFloat();
                escaner.nextLine();
                System.out.println("Dime la nota del 3er trimestre:");
                float nota3 = escaner.nextFloat();
                escaner.nextLine();

                float notaMedia = (nota1 + nota2 + nota3) / 3;

                if (notaMediaFinal <= notaMedia) {
                    notaMediaFinal = notaMedia;
                    nombreAlumnoFinal = nombreAlumno;
                }
            }
        }
        if (grupo.equals("D")) {
            for (int i = 0; i < 9; i++) {
                System.out.println("Dime el nombre del alumno:");
                String nombreAlumno = escaner.nextLine();


                System.out.println("Dime la nota del 1er trimestre:");
                float nota1 = escaner.nextFloat();
                escaner.nextLine();
                System.out.println("Dime la nota del 2o trimestre:");
                float nota2 = escaner.nextFloat();
                escaner.nextLine();
                System.out.println("Dime la nota del 3er trimestre:");
                float nota3 = escaner.nextFloat();
                escaner.nextLine();

                float notaMedia = (nota1 + nota2 + nota3) / 3;

                if (notaMediaFinal <= notaMedia) {
                    notaMediaFinal = notaMedia;
                    nombreAlumnoFinal = nombreAlumno;
                }
            }
        }
        System.out.println("La nota media más alta es:" + notaMediaFinal);
        System.out.println("Y es del alumno:" + nombreAlumnoFinal);
    }
}
