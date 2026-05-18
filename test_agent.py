import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.application.concierge.agent import simulate_concierge_interaction

def run_tests():
    print("Iniciando Pruebas del Agente Concierge (Simulación sin LLM)")
    print("-" * 50)
    
    interacciones = [
        "Quiero reservar una suite para mañana.",
        "¿Por qué usaron color dorado en el botón de pago?",
        "Hola, olvidé mi contraseña.",
        "¿Hay habitaciones disponibles en Panamá?"
    ]
    
    for msg in interacciones:
        print(f"Usuario: {msg}")
        respuesta = simulate_concierge_interaction(msg)
        print(f"Sistema: {respuesta}")
        print("-" * 50)

if __name__ == "__main__":
    run_tests()
