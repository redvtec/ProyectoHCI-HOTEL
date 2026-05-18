from typing import TypedDict, Annotated, Sequence
import operator
from langgraph.graph import StateGraph, END
from langchain_community.llms.ollama import Ollama

# Conexión al modelo local que ya tienes instalado
llm = Ollama(model="qwen2.5:3b", temperature=0.3)

class ConciergeState(TypedDict):
    messages: Annotated[Sequence[str], operator.add]
    intent: str
    user_id: int
    context: dict

def router_node(state: ConciergeState) -> dict:
    last_message = state["messages"][-1]
    prompt = f"Clasifica el siguiente mensaje en una de estas tres categorias: 'booking' (reserva, fechas, habitaciones), 'hci_design' (diseño, colores, botones), 'support' (ayuda general). Mensaje: '{last_message}'. Responde SOLO con la categoria."
    
    # Invocamos a tu Qwen de 1.9GB
    response = llm.invoke(prompt).strip().lower()
    
    intent = "support"
    if "booking" in response: intent = "booking"
    elif "hci" in response or "design" in response: intent = "hci_design"
    
    return {"intent": intent}

def concierge_node(state: ConciergeState) -> dict:
    from src.infrastructure.persistence.repository import HotelRepository
    
    last_message = state["messages"][-1]
    
    # Inyectamos el "Contexto" real del sistema (Los hoteles que de verdad existen)
    hoteles_disponibles = HotelRepository.get_all()
    nombres_hoteles = ", ".join([h.name for h in hoteles_disponibles])
    
    prompt = f"""Eres un Concierge de ultralujo en ASTRA HOTELS. 
    Tu objetivo es ayudar al usuario a reservar.
    Actualmente tenemos estos hoteles exclusivos disponibles: {nombres_hoteles}.
    Responde al siguiente mensaje de forma elegante, mencionando alguna de estas opciones si te piden recomendaciones.
    Mensaje del usuario: '{last_message}'"""
    
    response = llm.invoke(prompt).strip()
    return {"messages": [response]}

def design_critic_node(state: ConciergeState) -> dict:
    last_message = state["messages"][-1]
    prompt = f"Eres un experto en HCI y las 8 reglas de Shneiderman. Responde esta duda sobre el diseño de ASTRA HOTELS: '{last_message}'"
    response = llm.invoke(prompt).strip()
    return {"messages": [response]}

def support_node(state: ConciergeState) -> dict:
    last_message = state["messages"][-1]
    prompt = f"Eres el soporte técnico del hotel. Responde amablemente: '{last_message}'"
    response = llm.invoke(prompt).strip()
    return {"messages": [response]}

def route_intent(state: ConciergeState) -> str:
    if state["intent"] == "booking": return "concierge"
    elif state["intent"] == "hci_design": return "design_critic"
    return "support"

def build_concierge_graph():
    workflow = StateGraph(ConciergeState)
    workflow.add_node("router", router_node)
    workflow.add_node("concierge", concierge_node)
    workflow.add_node("design_critic", design_critic_node)
    workflow.add_node("support", support_node)
    
    workflow.set_entry_point("router")
    workflow.add_conditional_edges("router", route_intent, {
        "concierge": "concierge",
        "design_critic": "design_critic",
        "support": "support"
    })
    
    workflow.add_edge("concierge", END)
    workflow.add_edge("design_critic", END)
    workflow.add_edge("support", END)
    return workflow.compile()

# Instancia global del grafo compilado
concierge_app = build_concierge_graph()

def simulate_concierge_interaction(message: str, user_id: int = 1):
    state = {"messages": [message], "intent": "", "user_id": user_id, "context": {}}
    result = concierge_app.invoke(state)
    return result["messages"][-1]


