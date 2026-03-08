# Provider Agent

Responsável por:

- Integrações com APIs externas
- Normalização de dados
- Tratamento de erros
- Rate limit handling

Interface padrão:

def search(origin, destination, date) -> List[FlightResult]