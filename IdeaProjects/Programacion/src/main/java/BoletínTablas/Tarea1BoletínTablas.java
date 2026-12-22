package BoletínTablas;

public class Tarea1BoletínTablas {
    public static void main(String[] args) {
        Tarea1BoletínTablas diasDeLaSemana = new Tarea1BoletínTablas();
        String diasSemana [] = {"Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"};
        diasDeLaSemana.semana(diasSemana);
    }
    public void semana (String[] dias) {
        for (int i = 0; i < dias.length; i++) {
            System.out.println(dias[i]);
        }
    }
}
