import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama
load_dotenv()


def main():
    print("Hello from python-ev!")
    informations = """
Elon Musk (nato in Sudafrica nel 1971, naturalizzato canadese e statunitense) è un imprenditore e dirigente tecnologico noto per aver guidato o fondato alcune delle aziende più influenti nei settori dell'aerospazio, della mobilità elettrica, dell'intelligenza artificiale e dei social media.

Principali aziende e iniziative
SpaceX: costruttore aerospaziale e operatore satellitare (con rete Starlink), considerato il pilastro di maggior valore del suo ecosistema imprenditoriale.

Tesla: casa automobilistica e società energetica focalizzata su veicoli elettrici, accumulo energetico, guida autonoma e robotica; nel 2026 il dibattito attorno al gruppo ruota anche sull'espansione ingegneristica legata a AI e machine learning.

xAI: società dedicata all'intelligenza artificiale, al centro di molti dei suoi interventi pubblici recenti sull'evoluzione del software.

X (ex Twitter): piattaforma social e di comunicazione in tempo reale.

Neuralink: azienda impegnata nelle interfacce cervello-computer.

The Boring Company: società focalizzata su infrastrutture e scavo di tunnel.

Radici storiche: tra i primi passaggi che hanno finanziato la sua carriera rientra l'esperienza legata a PayPal (dopo i primi progetti software come Zip2).

Temi ricorrenti e dibattito recente
Futuro del lavoro e AI: Musk sostiene da tempo che intelligenza artificiale e robotica trasformeranno in profondità sia il lavoro digitale sia quello fisico, arrivando a ipotizzare scenari di abbondanza e "lavoro opzionale" su orizzonti di uno o due decenni — previsioni su cui economisti e analisti restano divisi (sia sui tempi sia sui meccanismi di reddito e transizione).

Stile di comunicazione e track record: alterna annunci molto ambiziosi (non sempre rispettati nei tempi indicati, come nel caso delle vecchie stime sui robotaxi) a una forte presenza mediatica e istituzionale.
"""

    summary_template = """
given the {informations} about a person I want you to create:
1. A short summary
2. two interesting facts about them
"""

    summary_prompt_template = PromptTemplate(
        input_variables=["informations"],
        template=summary_template,
    )
    llm = ChatOpenAI(temperature=1, model="gpt-6-luna")
    # llm = ChatOllama(temperature=0, model="gemma3:270m")
    chain = summary_prompt_template | llm
    response = chain.invoke({"informations": informations})
    print(response)
    print(response.content)


if __name__ == "__main__":
    main()
