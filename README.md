# CBO API

API RESTful pública desenvolvida em **Python** para consultar ocupações com base na [Classificação Brasileira de Ocupações](http://www.mtecbo.gov.br/cbosite/pages/home.jsf) (CBO).

## Tecnologias Utilizadas

- [Python](https://www.python.org/)
- [FastAPI](https://fastapi.tiangolo.com/)

## Instalação

1. **Crie o ambiente virtual**:

    ```bash
    python -m venv .venv
    ```

2. **Ative o ambiente virtual**:

    ```bash
    .venv\Scripts\Activate
    ```

3. **Instale as dependências**:

    ```bash
    pip install -r requirements.txt
    ```

## Execução em dev

```bash
fastapi dev app/main.py
```

## Uso

Com o servidor em execução, a documentação estará disponível em:

- ReDoc: http://127.0.0.1:8000/redoc
- Swagger: http://127.0.0.1:8000/docs
- Endpoints:

    | Método | Endpoint         | Descrição                                  |
    | ------ | ---------------- | ------------------------------------------ |
    | GET    | `/cbo`           | Lista todas as ocupações                   |
    | GET    | `/cbo?q=militar` | Busca ocupações pelo título                |
    | GET    | `/cbo/{codigo}`  | Retorna uma ocupação pelo código informado |

## CORS

API pública com acesso liberado para consumo via frontend.

## Licença

Este projeto está licenciado sob os termos da [Licença MIT](https://opensource.org/licenses/MIT).

## Autor

Rafael Carls
