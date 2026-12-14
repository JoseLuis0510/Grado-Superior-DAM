package es.iesguzmanes.ProyectoPrincipalTarea4;

import org.apache.logging.log4j.LogManager;
import org.apache.logging.log4j.Logger;

import groupIdes.iesguzmanes.artifactIdmis_utiles.Calculadora;

public class Main {

	private static final Logger logger = LogManager.getLogger(Main.class);

	public static void main(String[] args) {
		int resultado = Calculadora.sumar(2, 3);
		logger.info("Resultado de la suma: " + resultado);
		logger.error("Ejemplo de registro de error para comprobar Log4j 2");
	}
}