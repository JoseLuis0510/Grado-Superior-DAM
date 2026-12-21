package Pruebas;

public class CalculadoraSaludarVoid {
    public static void main(String[] args) {
        CalculadoraSaludarVoid miCalculadora = new CalculadoraSaludarVoid();
        miCalculadora.saludar("Selu"); // Llamada al método
    }

    // 1. Método que no devuelve valor y no tiene parámetros
    public void saludar(String nombrePersona) {
        System.out.println("Hola, soy la Calculadora," + nombrePersona);
    }
}
